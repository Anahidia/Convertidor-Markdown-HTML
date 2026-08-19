'use client';

import React, { useRef } from 'react';
import { Bold, Italic, Heading1, Heading2, Code, Quote, Link as LinkIcon, Image as ImageIcon, Table, Trash2, Upload } from 'lucide-react';

interface MarkdownEditorProps {
  value: string;
  onChange: (value: string) => void;
}

export const MarkdownEditor: React.FC<MarkdownEditorProps> = ({ value, onChange }) => {
  const textareaRef = useRef<HTMLTextAreaElement>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  const insertFormatting = (prefix: string, suffix: string = '') => {
    const textarea = textareaRef.current;
    if (!textarea) return;

    const start = textarea.selectionStart;
    const end = textarea.selectionEnd;
    const selectedText = value.substring(start, end);

    const replacement = `${prefix}${selectedText || 'texto'}${suffix}`;
    const newValue = value.substring(0, start) + replacement + value.substring(end);

    onChange(newValue);

    setTimeout(() => {
      textarea.focus();
      textarea.setSelectionRange(start + prefix.length, start + prefix.length + (selectedText ? selectedText.length : 5));
    }, 0);
  };

  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (event) => {
      const content = event.target?.result as string;
      if (content) onChange(content);
    };
    reader.readAsText(file);
  };

  return (
    <div className="flex flex-col h-full bg-white border border-slate-200 rounded-xl shadow-sm overflow-hidden">
      {/* Editor Toolbar */}
      <div className="bg-slate-50 border-b border-slate-200 px-3 py-2 flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-1">
          <button
            onClick={() => insertFormatting('**', '**')}
            className="p-1.5 hover:bg-slate-200 text-slate-700 rounded transition"
            title="Negrita (**texto**)"
          >
            <Bold className="w-4 h-4" />
          </button>
          <button
            onClick={() => insertFormatting('*', '*')}
            className="p-1.5 hover:bg-slate-200 text-slate-700 rounded transition"
            title="Cursiva (*texto*)"
          >
            <Italic className="w-4 h-4" />
          </button>
          <div className="w-px h-4 bg-slate-300 mx-1" />
          <button
            onClick={() => insertFormatting('# ')}
            className="p-1.5 hover:bg-slate-200 text-slate-700 rounded transition"
            title="Título H1 (# Título)"
          >
            <Heading1 className="w-4 h-4" />
          </button>
          <button
            onClick={() => insertFormatting('## ')}
            className="p-1.5 hover:bg-slate-200 text-slate-700 rounded transition"
            title="Título H2 (## Título)"
          >
            <Heading2 className="w-4 h-4" />
          </button>
          <div className="w-px h-4 bg-slate-300 mx-1" />
          <button
            onClick={() => insertFormatting('```python\n', '\n```')}
            className="p-1.5 hover:bg-slate-200 text-slate-700 rounded transition"
            title="Bloque de código (```code```)"
          >
            <Code className="w-4 h-4" />
          </button>
          <button
            onClick={() => insertFormatting('> ')}
            className="p-1.5 hover:bg-slate-200 text-slate-700 rounded transition"
            title="Cita (> Texto)"
          >
            <Quote className="w-4 h-4" />
          </button>
          <button
            onClick={() => insertFormatting('[', '](https://example.com)')}
            className="p-1.5 hover:bg-slate-200 text-slate-700 rounded transition"
            title="Enlace [texto](url)"
          >
            <LinkIcon className="w-4 h-4" />
          </button>
          <button
            onClick={() => insertFormatting('![alt](', ')')}
            className="p-1.5 hover:bg-slate-200 text-slate-700 rounded transition"
            title="Imagen ![alt](url)"
          >
            <ImageIcon className="w-4 h-4" />
          </button>
          <button
            onClick={() => insertFormatting('| Header 1 | Header 2 |\n|---|---|\n| Cell 1 | Cell 2 |\n')}
            className="p-1.5 hover:bg-slate-200 text-slate-700 rounded transition"
            title="Insertar Tabla Markdown"
          >
            <Table className="w-4 h-4" />
          </button>
        </div>

        <div className="flex items-center gap-2">
          <input
            type="file"
            ref={fileInputRef}
            onChange={handleFileUpload}
            accept=".md,.txt,.markdown"
            className="hidden"
          />
          <button
            onClick={() => fileInputRef.current?.click()}
            className="px-2.5 py-1 text-xs bg-slate-200 hover:bg-slate-300 text-slate-700 rounded-md font-medium transition flex items-center gap-1"
            title="Cargar archivo .md desde disco"
          >
            <Upload className="w-3.5 h-3.5" />
            <span>Cargar .md</span>
          </button>
          <button
            onClick={() => onChange('')}
            className="p-1.5 hover:bg-rose-100 text-rose-600 rounded transition"
            title="Limpiar editor"
          >
            <Trash2 className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Editor Textarea */}
      <textarea
        ref={textareaRef}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder="Escribe o pega tu texto en formato Markdown aquí..."
        className="flex-1 w-full p-4 font-mono text-sm leading-relaxed text-slate-800 focus:outline-none resize-none bg-white"
        spellCheck="false"
      />
    </div>
  );
};
