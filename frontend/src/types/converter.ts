export interface DocumentStats {
  words: number;
  characters: number;
  lines: number;
  headings: number;
  links: number;
  images: number;
  code_blocks: number;
}

export interface RegexPatternInfo {
  name: string;
  pattern: string;
  description: string;
  example_before: string;
  example_after: string;
}

export interface ConversionResponse {
  html_content: string;
  full_document: string;
  theme: string;
  execution_time_ms: number;
  stats: DocumentStats;
  patterns_used: RegexPatternInfo[];
}

export interface ThemeInfo {
  id: string;
  name: string;
  description: string;
  css: string;
  preview_bg: string;
  preview_color: string;
}

export interface ConversionRequest {
  markdown: string;
  theme: string;
  custom_css?: string;
  title?: string;
}
