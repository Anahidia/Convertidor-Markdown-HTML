'use client';

import React, { useState } from 'react';
import { Eye, Code, Copy, Check } from 'lucide-react';

interface PreviewPaneProps {
  fullDocument: string;
  htmlContent: string;
  isLoading: boolean;
}

export const PreviewPane: React.FC<PreviewPaneProps> = ({
  fullDocument,
  htmlContent,
  isLoading
}) => {
  const [activeTab, setActiveTab] = useState<'preview' | 'code'>('preview');
  const [copiedCode, setCopiedCode] = useState(false);

  const handleCopyCode = () => {
    const textToCopy = activeTab === 'code' ? fullDocument : htmlContent;
    navigator.clipboard.writeText(textToCopy);
    setCopiedCode(true);
    setTimeout(() => setCopiedCode(false), 2000);
  };

  return (
    <div className="flex flex-col h-full bg-white border border-slate-200 rounded-xl shadow-sm overflow-hidden">
      {/* Tab Switcher Header */}
      <div className="bg-slate-50 border-b border-slate-200 px-3 py-2 flex items-center justify-between">
        <div className="flex items-center gap-1 bg-slate-200/60 p-1 rounded-lg">
          <button
            onClick={() => setActiveTab('preview')}
            className={`px-3 py-1 text-xs font-medium rounded-md transition flex items-center gap-1.5 ${
              activeTab === 'preview'
                ? 'bg-white text-sky-600 shadow-sm'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            <Eye className="w-3.5 h-3.5" />
            <span>Vista Previa Renderizada</span>
          </button>
          <button
            onClick={() => setActiveTab('code')}
            className={`px-3 py-1 text-xs font-medium rounded-md transition flex items-center gap-1.5 ${
              activeTab === 'code'
                ? 'bg-white text-sky-600 shadow-sm'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            <Code className="w-3.5 h-3.5" />
            <span>Código HTML Generado</span>
          </button>
        </div>

        <button
          onClick={handleCopyCode}
          className="px-2.5 py-1 text-xs bg-slate-100 hover:bg-slate-200 border border-slate-300 text-slate-700 rounded-md font-medium transition flex items-center gap-1"
        >
          {copiedCode ? (
            <>
              <Check className="w-3.5 h-3.5 text-emerald-600" />
              <span className="text-emerald-600">Copiado</span>
            </>
          ) : (
            <>
              <Copy className="w-3.5 h-3.5" />
              <span>Copiar</span>
            </>
          )}
        </button>
      </div>

      {/* Pane Content */}
      <div className="flex-1 relative overflow-hidden bg-slate-50">
        {isLoading && (
          <div className="absolute inset-0 bg-white/70 backdrop-blur-sm z-20 flex items-center justify-center">
            <div className="flex items-center gap-2 text-sky-600 font-medium text-sm">
              <div className="w-4 h-4 border-2 border-sky-600 border-t-transparent rounded-full animate-spin" />
              <span>Procesando Regex en Python...</span>
            </div>
          </div>
        )}

        {activeTab === 'preview' ? (
          <iframe
            title="Rendered HTML Preview"
            srcDoc={fullDocument}
            className="w-full h-full border-none bg-white"
            sandbox="allow-same-origin"
          />
        ) : (
          <div className="w-full h-full overflow-auto p-4 bg-slate-900 text-slate-100 font-mono text-xs leading-relaxed">
            <pre className="whitespace-pre-wrap break-all">{fullDocument}</pre>
          </div>
        )}
      </div>
    </div>
  );
};
