'use client';

import React, { useState, useEffect, useCallback } from 'react';
import { Header } from '@/components/Header';
import { MarkdownEditor } from '@/components/MarkdownEditor';
import { PreviewPane } from '@/components/PreviewPane';
import { TemplateSelector } from '@/components/TemplateSelector';
import { RegexInspector } from '@/components/RegexInspector';
import { StatsBadge } from '@/components/StatsBadge';
import { MARKDOWN_PRESETS } from '@/lib/presets';
import { fetchThemes, convertMarkdown, fetchRegexPatterns, downloadHtmlFile } from '@/lib/api';
import { ThemeInfo, ConversionResponse, RegexPatternInfo } from '@/types/converter';

export default function Home() {
  const [markdown, setMarkdown] = useState<string>(MARKDOWN_PRESETS[0].markdown);
  const [selectedTheme, setSelectedTheme] = useState<string>('clean-modern');
  const [customCss, setCustomCss] = useState<string>('');
  const [themes, setThemes] = useState<ThemeInfo[]>([]);
  const [regexPatterns, setRegexPatterns] = useState<RegexPatternInfo[]>([]);
  const [conversionData, setConversionData] = useState<ConversionResponse | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [isRegexModalOpen, setIsRegexModalOpen] = useState<boolean>(false);
  const [copied, setCopied] = useState<boolean>(false);

  // Cargar temas y patrones regex al iniciar
  useEffect(() => {
    async function init() {
      const themesList = await fetchThemes();
      setThemes(themesList);
      const patterns = await fetchRegexPatterns();
      setRegexPatterns(patterns);
    }
    init();
  }, []);

  // Función de conversión
  const handleConvert = useCallback(async (md: string, theme: string, css: string) => {
    if (!md) {
      setConversionData({
        html_content: '',
        full_document: '',
        theme,
        execution_time_ms: 0,
        stats: {
          words: 0,
          characters: 0,
          lines: 0,
          headings: 0,
          links: 0,
          images: 0,
          code_blocks: 0
        },
        patterns_used: []
      });
      return;
    }

    setIsLoading(true);
    try {
      const res = await convertMarkdown({
        markdown: md,
        theme,
        custom_css: css,
        title: 'Documento Convertido'
      });
      setConversionData(res);
    } catch (error) {
      console.error('Error durante la conversión:', error);
    } finally {
      setIsLoading(false);
    }
  }, []);

  // Debounce para conversión automática
  useEffect(() => {
    const timer = setTimeout(() => {
      handleConvert(markdown, selectedTheme, customCss);
    }, 250);

    return () => clearTimeout(timer);
  }, [markdown, selectedTheme, customCss, handleConvert]);

  const handleExport = () => {
    if (conversionData?.full_document) {
      downloadHtmlFile(conversionData.full_document, `documento_${selectedTheme}.html`);
    }
  };

  const handleCopyHtml = () => {
    if (conversionData?.full_document) {
      navigator.clipboard.writeText(conversionData.full_document);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }
  };

  const currentThemeObj = themes.find(t => t.id === selectedTheme);

  return (
    <div className="flex flex-col min-h-screen bg-slate-100">
      {/* Header */}
      <Header
        onSelectPreset={(md) => setMarkdown(md)}
        onExport={handleExport}
        onCopyHtml={handleCopyHtml}
        onOpenRegexInspector={() => setIsRegexModalOpen(true)}
        copied={copied}
      />

      {/* Main Workspace Area */}
      <main className="flex-1 flex flex-col p-4 sm:p-6 max-w-[1700px] w-full mx-auto gap-4">
        {/* Template & Custom CSS Selector Bar */}
        <TemplateSelector
          themes={themes}
          selectedTheme={selectedTheme}
          onSelectTheme={(themeId) => setSelectedTheme(themeId)}
          customCss={customCss}
          onChangeCustomCss={(css) => setCustomCss(css)}
        />

        {/* Split Grid: Editor (Left) & Preview (Right) */}
        <div className="flex-1 grid grid-cols-1 lg:grid-cols-2 gap-4 min-h-[580px]">
          <MarkdownEditor
            value={markdown}
            onChange={(val) => setMarkdown(val)}
          />

          <PreviewPane
            fullDocument={conversionData?.full_document || ''}
            htmlContent={conversionData?.html_content || ''}
            isLoading={isLoading}
          />
        </div>
      </main>

      {/* Footer Stats Bar */}
      <StatsBadge
        stats={conversionData?.stats || null}
        executionTimeMs={conversionData?.execution_time_ms || 0}
        themeName={currentThemeObj?.name || selectedTheme}
      />

      {/* Regex Inspector Modal */}
      <RegexInspector
        isOpen={isRegexModalOpen}
        onClose={() => setIsRegexModalOpen(false)}
        patterns={regexPatterns.length > 0 ? regexPatterns : (conversionData?.patterns_used || [])}
      />
    </div>
  );
}
