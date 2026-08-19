'use client';

import React, { useState } from 'react';
import { ThemeInfo } from '@/types/converter';
import { Palette, Sliders, ChevronDown, ChevronUp } from 'lucide-react';

interface TemplateSelectorProps {
  themes: ThemeInfo[];
  selectedTheme: string;
  onSelectTheme: (themeId: string) => void;
  customCss: string;
  onChangeCustomCss: (css: string) => void;
}

export const TemplateSelector: React.FC<TemplateSelectorProps> = ({
  themes,
  selectedTheme,
  onSelectTheme,
  customCss,
  onChangeCustomCss
}) => {
  const [showCustomCssDrawer, setShowCustomCssDrawer] = useState(false);

  const activeTheme = themes.find(t => t.id === selectedTheme) || themes[0];

  return (
    <div className="bg-white border border-slate-200 rounded-xl p-3 shadow-sm mb-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex items-center gap-2">
          <div className="p-1.5 bg-sky-100 text-sky-600 rounded-lg">
            <Palette className="w-4 h-4" />
          </div>
          <div>
            <h3 className="text-xs font-bold text-slate-800 uppercase tracking-wider">
              Plantilla CSS del Documento
            </h3>
            <p className="text-[11px] text-slate-500">
              {activeTheme?.description || 'Selecciona un estilo de inyección CSS'}
            </p>
          </div>
        </div>

        <div className="flex items-center gap-2">
          {/* Custom CSS Toggle Button */}
          <button
            onClick={() => setShowCustomCssDrawer(!showCustomCssDrawer)}
            className={`px-2.5 py-1 text-xs rounded-lg border font-medium transition flex items-center gap-1 ${
              customCss.trim().length > 0 || showCustomCssDrawer
                ? 'bg-sky-50 border-sky-300 text-sky-700'
                : 'bg-slate-100 border-slate-200 text-slate-700 hover:bg-slate-200'
            }`}
          >
            <Sliders className="w-3.5 h-3.5" />
            <span>CSS Personalizado {customCss.trim().length > 0 && '•'}</span>
            {showCustomCssDrawer ? (
              <ChevronUp className="w-3.5 h-3.5 ml-0.5" />
            ) : (
              <ChevronDown className="w-3.5 h-3.5 ml-0.5" />
            )}
          </button>
        </div>
      </div>

      {/* Theme Pill Buttons */}
      <div className="flex flex-wrap gap-2 mt-3">
        {themes.map((theme) => {
          const isSelected = theme.id === selectedTheme;
          return (
            <button
              key={theme.id}
              onClick={() => onSelectTheme(theme.id)}
              className={`px-3 py-1.5 rounded-lg text-xs font-medium border transition flex items-center gap-2 ${
                isSelected
                  ? 'bg-slate-900 text-white border-slate-900 shadow-sm'
                  : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100 hover:border-slate-300'
              }`}
            >
              <span
                className="w-3 h-3 rounded-full border border-black/20"
                style={{ backgroundColor: theme.preview_bg, borderColor: theme.preview_color }}
              />
              <span>{theme.name}</span>
            </button>
          );
        })}
      </div>

      {/* Drawer for Custom CSS Injection */}
      {showCustomCssDrawer && (
        <div className="mt-3 pt-3 border-t border-slate-200 animate-fadeIn">
          <label className="block text-xs font-medium text-slate-700 mb-1">
            Inyección de CSS Personalizado (Se agregará al final de la plantilla):
          </label>
          <textarea
            value={customCss}
            onChange={(e) => onChangeCustomCss(e.target.value)}
            placeholder="/* Ejemplo: */&#10;body { font-size: 18px; }&#10;.container { border-color: #3b82f6; }"
            className="w-full h-24 p-2.5 font-mono text-xs bg-slate-900 text-emerald-400 rounded-lg focus:outline-none focus:ring-2 focus:ring-sky-500"
            spellCheck="false"
          />
        </div>
      )}
    </div>
  );
};
