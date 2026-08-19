import { ConversionRequest, ConversionResponse, ThemeInfo, RegexPatternInfo } from '@/types/converter';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function fetchThemes(): Promise<ThemeInfo[]> {
  try {
    const res = await fetch(`${API_BASE_URL}/api/themes`);
    if (!res.ok) throw new Error('Error al cargar plantillas');
    return await res.json();
  } catch (error) {
    console.error('API Error fetchThemes:', error);
    // Fallback por si la API aún no está disponible
    return [
      {
        id: 'clean-modern',
        name: 'Clean Modern',
        description: 'Estilo claro y contemporáneo con tipografía sans-serif refinada.',
        css: '',
        preview_bg: '#ffffff',
        preview_color: '#2563eb'
      },
      {
        id: 'dark-cyber',
        name: 'Dark Cyber',
        description: 'Estilo oscuro futurista con destellos neón cian/verde.',
        css: '',
        preview_bg: '#090d16',
        preview_color: '#06b6d4'
      },
      {
        id: 'academic-paper',
        name: 'Academic Paper',
        description: 'Estilo impreso tradicional con fuentes Serif elegantes.',
        css: '',
        preview_bg: '#fbf9f5',
        preview_color: '#451a03'
      },
      {
        id: 'github-style',
        name: 'GitHub Style',
        description: 'Fiel réplica del diseño Markdown de repositorios GitHub.',
        css: '',
        preview_bg: '#ffffff',
        preview_color: '#1f2328'
      },
      {
        id: 'warm-sepia',
        name: 'Warm Sepia',
        description: 'Tonos cálidos y agradables para reducir la fatiga visual.',
        css: '',
        preview_bg: '#f3ebd7',
        preview_color: '#78350f'
      }
    ];
  }
}

export async function convertMarkdown(request: ConversionRequest): Promise<ConversionResponse> {
  const res = await fetch(`${API_BASE_URL}/api/convert`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(request),
  });

  if (!res.ok) {
    throw new Error('Falló la conversión de Markdown');
  }

  return await res.json();
}

export async function fetchRegexPatterns(): Promise<RegexPatternInfo[]> {
  try {
    const res = await fetch(`${API_BASE_URL}/api/regex-patterns`);
    if (!res.ok) throw new Error('Error al cargar expresiones regulares');
    return await res.json();
  } catch (error) {
    console.error('API Error fetchRegexPatterns:', error);
    return [];
  }
}

export function downloadHtmlFile(fullDocument: string, filename: string = 'documento.html') {
  const blob = new Blob([fullDocument], { type: 'text/html;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.setAttribute('download', filename);
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
}
