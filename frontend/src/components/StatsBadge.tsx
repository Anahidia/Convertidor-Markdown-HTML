'use client';

import React from 'react';
import { DocumentStats } from '@/types/converter';
import { Clock, FileText, Hash, Link as LinkIcon, Image as ImageIcon, Code } from 'lucide-react';

interface StatsBadgeProps {
  stats: DocumentStats | null;
  executionTimeMs: number;
  themeName: string;
}

export const StatsBadge: React.FC<StatsBadgeProps> = ({
  stats,
  executionTimeMs,
  themeName
}) => {
  if (!stats) return null;

  return (
    <div className="bg-slate-900 border-t border-slate-800 text-slate-400 py-2 px-4 text-xs flex flex-wrap items-center justify-between gap-4">
      <div className="flex items-center flex-wrap gap-4">
        <span className="flex items-center gap-1.5 text-sky-400 font-medium">
          <Clock className="w-3.5 h-3.5" />
          <span>Regex Time: <strong className="text-white font-mono">{executionTimeMs} ms</strong></span>
        </span>
        <span className="flex items-center gap-1">
          <FileText className="w-3.5 h-3.5 text-slate-500" />
          <span>Palabras: <strong className="text-slate-200">{stats.words}</strong></span>
        </span>
        <span className="flex items-center gap-1">
          <span>Caracteres: <strong className="text-slate-200">{stats.characters}</strong></span>
        </span>
        <span className="flex items-center gap-1">
          <Hash className="w-3.5 h-3.5 text-slate-500" />
          <span>Títulos: <strong className="text-slate-200">{stats.headings}</strong></span>
        </span>
        <span className="flex items-center gap-1">
          <LinkIcon className="w-3.5 h-3.5 text-slate-500" />
          <span>Enlaces: <strong className="text-slate-200">{stats.links}</strong></span>
        </span>
        <span className="flex items-center gap-1">
          <Code className="w-3.5 h-3.5 text-slate-500" />
          <span>Bloques Código: <strong className="text-slate-200">{stats.code_blocks}</strong></span>
        </span>
      </div>

      <div>
        <span>Plantilla activa: <strong className="text-sky-400 font-medium">{themeName}</strong></span>
      </div>
    </div>
  );
};
