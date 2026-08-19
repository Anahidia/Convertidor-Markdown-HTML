'use client';

import React from 'react';
import { FileCode, Download, Copy, Code2, Sparkles, BookOpen } from 'lucide-react';
import { MARKDOWN_PRESETS } from '@/lib/presets';

interface HeaderProps {
  onSelectPreset: (markdown: string) => void;
  onExport: () => void;
  onCopyHtml: () => void;
  onOpenRegexInspector: () => void;
  copied: boolean;
}

export const Header: React.FC<HeaderProps> = ({
  onSelectPreset,
  onExport,
  onCopyHtml,
  onOpenRegexInspector,
  copied
}) => {
  return (
    <header className="bg-slate-900 border-b border-slate-800 text-white py-3 px-4 sm:px-6 flex flex-wrap items-center justify-between gap-4 sticky top-0 z-30 shadow-md">
      <div className="flex items-center gap-3">
        <div className="bg-gradient-to-tr from-sky-500 to-blue-600 p-2 rounded-lg text-white shadow-lg shadow-sky-500/20">
          <FileCode className="w-6 h-6" />
        </div>
        <div>
          <div className="flex items-center gap-2">
            <h1 className="font-bold text-lg tracking-tight">Convertidor Markdown &rarr; HTML</h1>
            <span className="bg-sky-500/10 text-sky-400 border border-sky-500/30 text-xs px-2 py-0.5 rounded-full font-mono font-medium flex items-center gap-1">
              <Sparkles className="w-3 h-3" /> Python Regex Engine
            </span>
          </div>
          <p className="text-slate-400 text-xs hidden sm:block">
            Parseo de texto con Expresiones Regulares en Python & Sistema de Plantillas CSS
          </p>
        </div>
      </div>

      <div className="flex items-center flex-wrap gap-2">
        {/* Preset Selector */}
        <div className="relative flex items-center">
          <select
            onChange={(e) => {
              const preset = MARKDOWN_PRESETS.find(p => p.id === e.target.value);
              if (preset) onSelectPreset(preset.markdown);
            }}
            defaultValue="demo-completo"
            className="bg-slate-800 text-slate-200 border border-slate-700 rounded-lg px-3 py-1.5 text-xs focus:outline-none focus:ring-2 focus:ring-sky-500 cursor-pointer"
          >
            <option disabled value="">Cargar Ejemplo...</option>
            {MARKDOWN_PRESETS.map((preset) => (
              <option key={preset.id} value={preset.id}>
                📄 {preset.name}
              </option>
            ))}
          </select>
        </div>

        {/* Regex Inspector Button */}
        <button
          onClick={onOpenRegexInspector}
          className="bg-slate-800 hover:bg-slate-700 text-sky-400 border border-sky-500/30 hover:border-sky-500/60 px-3 py-1.5 rounded-lg text-xs font-medium transition flex items-center gap-1.5"
          title="Ver expresiones regulares utilizadas"
        >
          <Code2 className="w-4 h-4" />
          <span>Regex Inspector</span>
        </button>

        {/* Copy HTML Button */}
        <button
          onClick={onCopyHtml}
          className="bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 px-3 py-1.5 rounded-lg text-xs font-medium transition flex items-center gap-1.5"
        >
          <Copy className="w-4 h-4 text-emerald-400" />
          <span>{copied ? '¡Copiado!' : 'Copiar HTML'}</span>
        </button>

        {/* Download HTML File Button */}
        <button
          onClick={onExport}
          className="bg-gradient-to-r from-sky-500 to-blue-600 hover:from-sky-600 hover:to-blue-700 text-white font-semibold px-4 py-1.5 rounded-lg text-xs transition shadow-md shadow-sky-500/20 flex items-center gap-1.5"
        >
          <Download className="w-4 h-4" />
          <span>Exportar .HTML</span>
        </button>
      </div>
    </header>
  );
};
