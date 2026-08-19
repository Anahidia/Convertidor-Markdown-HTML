'use client';

import React from 'react';
import { RegexPatternInfo } from '@/types/converter';
import { X, Zap, Code2, ArrowRight } from 'lucide-react';

interface RegexInspectorProps {
  isOpen: boolean;
  onClose: () => void;
  patterns: RegexPatternInfo[];
}

export const RegexInspector: React.FC<RegexInspectorProps> = ({
  isOpen,
  onClose,
  patterns
}) => {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 bg-slate-900/70 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="bg-slate-900 border border-slate-800 text-white rounded-2xl max-w-4xl w-full max-h-[85vh] flex flex-col shadow-2xl overflow-hidden">
        {/* Modal Header */}
        <div className="p-4 sm:p-6 border-b border-slate-800 flex items-center justify-between bg-slate-950">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-sky-500/20 border border-sky-500/40 text-sky-400 rounded-xl">
              <Zap className="w-6 h-6" />
            </div>
            <div>
              <h2 className="text-lg font-bold text-white flex items-center gap-2">
                Regex Inspector &bull; El Superpoder del Procesamiento de Texto
              </h2>
              <p className="text-xs text-slate-400">
                Demostración didáctica de las expresiones regulares compiladas en Python (`re`) para parsear Markdown sin librerías externas.
              </p>
            </div>
          </div>
          <button
            onClick={onClose}
            className="p-1.5 hover:bg-slate-800 text-slate-400 hover:text-white rounded-lg transition"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Modal Body: List of Patterns */}
        <div className="flex-1 overflow-y-auto p-4 sm:p-6 space-y-4 bg-slate-900">
          {patterns.map((item, idx) => (
            <div
              key={idx}
              className="bg-slate-800/80 border border-slate-700/80 rounded-xl p-4 transition hover:border-sky-500/50"
            >
              <div className="flex flex-wrap items-center justify-between gap-2 mb-2">
                <span className="font-semibold text-sky-400 text-sm flex items-center gap-1.5">
                  <Code2 className="w-4 h-4" />
                  {item.name}
                </span>
                <code className="bg-slate-950 text-amber-400 px-3 py-1 rounded-md text-xs font-mono border border-slate-700">
                  {item.pattern}
                </code>
              </div>

              <p className="text-xs text-slate-300 mb-3">{item.description}</p>

              {/* Before and After Examples */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
                <div className="bg-slate-950/80 p-2.5 rounded-lg border border-slate-800">
                  <span className="text-[10px] uppercase font-bold text-slate-500 block mb-1">
                    Entrada Markdown:
                  </span>
                  <pre className="font-mono text-slate-300 whitespace-pre-wrap">
                    {item.example_before}
                  </pre>
                </div>
                <div className="bg-slate-950/80 p-2.5 rounded-lg border border-slate-800">
                  <span className="text-[10px] uppercase font-bold text-sky-400 block mb-1">
                    Salida HTML (Regex Replaced):
                  </span>
                  <pre className="font-mono text-emerald-400 whitespace-pre-wrap">
                    {item.example_after}
                  </pre>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Modal Footer */}
        <div className="p-4 border-t border-slate-800 bg-slate-950 text-right">
          <button
            onClick={onClose}
            className="px-4 py-2 bg-sky-600 hover:bg-sky-500 text-white rounded-lg text-xs font-semibold transition"
          >
            Entendido
          </button>
        </div>
      </div>
    </div>
  );
};
