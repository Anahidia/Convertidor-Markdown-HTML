from typing import Dict, List, Tuple, Optional
from app.schemas import ThemeInfo

THEMES: Dict[str, ThemeInfo] = {
    "clean-modern": ThemeInfo(
        id="clean-modern",
        name="Clean Modern",
        description="Estilo claro y contemporáneo con tipografía sans-serif refinada y espacios holgados.",
        preview_bg="#ffffff",
        preview_color="#2563eb",
        css="""
:root {
  --bg-color: #f8fafc;
  --text-color: #0f172a;
  --container-bg: #ffffff;
  --heading-color: #1e293b;
  --link-color: #2563eb;
  --link-hover: #1d4ed8;
  --code-bg: #f1f5f9;
  --code-text: #0f172a;
  --blockquote-bg: #eff6ff;
  --blockquote-border: #3b82f6;
  --table-border: #e2e8f0;
  --hr-color: #e2e8f0;
}

body {
  font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
  line-height: 1.7;
  color: var(--text-color);
  background-color: var(--bg-color);
  margin: 0;
  padding: 2rem 1rem;
}

.container {
  max-width: 850px;
  margin: 0 auto;
  background-color: var(--container-bg);
  padding: 2.5rem 3rem;
  border-radius: 12px;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
  border: 1px solid #e2e8f0;
}

h1, h2, h3, h4, h5, h6 {
  color: var(--heading-color);
  font-weight: 700;
  line-height: 1.3;
  margin-top: 1.8em;
  margin-bottom: 0.8em;
}

h1 { font-size: 2.25rem; border-bottom: 2px solid var(--hr-color); padding-bottom: 0.5rem; }
h2 { font-size: 1.75rem; border-bottom: 1px solid var(--hr-color); padding-bottom: 0.3rem; }
h3 { font-size: 1.35rem; }

a { color: var(--link-color); text-decoration: none; font-weight: 500; }
a:hover { color: var(--link-hover); text-decoration: underline; }

blockquote {
  background-color: var(--blockquote-bg);
  border-left: 4px solid var(--blockquote-border);
  margin: 1.5rem 0;
  padding: 1rem 1.25rem;
  border-radius: 0 8px 8px 0;
  color: #1e3a8a;
}

pre {
  background-color: var(--code-bg);
  color: var(--code-text);
  padding: 1.25rem;
  border-radius: 8px;
  overflow-x: auto;
  border: 1px solid var(--table-border);
  font-family: 'Fira Code', Consolas, Monaco, 'Andale Mono', monospace;
  font-size: 0.9rem;
}

code {
  background-color: var(--code-bg);
  color: #c026d3;
  padding: 0.2rem 0.4rem;
  border-radius: 4px;
  font-family: 'Fira Code', Consolas, monospace;
  font-size: 0.9em;
}

pre code {
  background-color: transparent;
  color: inherit;
  padding: 0;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin: 1.5rem 0;
}

th, td {
  border: 1px solid var(--table-border);
  padding: 0.75rem 1rem;
  text-align: left;
}

th {
  background-color: #f8fafc;
  font-weight: 600;
}

hr {
  border: none;
  height: 1px;
  background-color: var(--hr-color);
  margin: 2rem 0;
}

img {
  max-width: 100%;
  height: auto;
  border-radius: 8px;
}
"""
    ),
    "dark-cyber": ThemeInfo(
        id="dark-cyber",
        name="Dark Cyber",
        description="Estilo oscuro futurista con destellos neón cian/verde para programación.",
        preview_bg="#090d16",
        preview_color="#06b6d4",
        css="""
:root {
  --bg-color: #090d16;
  --text-color: #cbd5e1;
  --container-bg: #0f172a;
  --heading-color: #38bdf8;
  --link-color: #22d3ee;
  --link-hover: #67e8f9;
  --code-bg: #020617;
  --code-text: #4ade80;
  --blockquote-bg: #1e1b4b;
  --blockquote-border: #818cf8;
  --table-border: #334155;
  --hr-color: #334155;
}

body {
  font-family: 'Segoe UI', system-ui, sans-serif;
  line-height: 1.7;
  color: var(--text-color);
  background-color: var(--bg-color);
  margin: 0;
  padding: 2rem 1rem;
}

.container {
  max-width: 850px;
  margin: 0 auto;
  background-color: var(--container-bg);
  padding: 2.5rem 3rem;
  border-radius: 12px;
  border: 1px solid #1e293b;
  box-shadow: 0 0 25px rgba(56, 189, 248, 0.08);
}

h1, h2, h3, h4, h5, h6 {
  color: var(--heading-color);
  font-weight: 700;
  margin-top: 1.8em;
  margin-bottom: 0.8em;
  text-shadow: 0 0 10px rgba(56, 189, 248, 0.2);
}

h1 { font-size: 2.25rem; border-bottom: 2px solid #1e293b; padding-bottom: 0.5rem; }
h2 { font-size: 1.75rem; border-bottom: 1px solid #1e293b; padding-bottom: 0.3rem; }

a { color: var(--link-color); text-decoration: none; }
a:hover { color: var(--link-hover); text-shadow: 0 0 8px rgba(34, 211, 238, 0.5); }

blockquote {
  background-color: var(--blockquote-bg);
  border-left: 4px solid var(--blockquote-border);
  margin: 1.5rem 0;
  padding: 1rem 1.25rem;
  border-radius: 0 8px 8px 0;
  color: #c7d2fe;
}

pre {
  background-color: var(--code-bg);
  color: var(--code-text);
  padding: 1.25rem;
  border-radius: 8px;
  overflow-x: auto;
  border: 1px solid #1e293b;
  font-family: 'Consolas', 'Fira Code', monospace;
}

code {
  background-color: #1e293b;
  color: #f43f5e;
  padding: 0.2rem 0.4rem;
  border-radius: 4px;
  font-family: monospace;
}

pre code { background-color: transparent; color: inherit; padding: 0; }

table { width: 100%; border-collapse: collapse; margin: 1.5rem 0; }
th, td { border: 1px solid var(--table-border); padding: 0.75rem 1rem; }
th { background-color: #1e293b; color: #f8fafc; }
hr { border: none; height: 1px; background-color: var(--hr-color); margin: 2rem 0; }
img { max-width: 100%; border-radius: 8px; border: 1px solid #334155; }
"""
    ),
    "academic-paper": ThemeInfo(
        id="academic-paper",
        name="Academic Paper",
        description="Estilo impreso tradicional con fuentes Serif elegantes, ideal para documentos formales.",
        preview_bg="#fbf9f5",
        preview_color="#451a03",
        css="""
:root {
  --bg-color: #f4f1ea;
  --text-color: #262626;
  --container-bg: #fffdf9;
  --heading-color: #1c1917;
  --link-color: #9a3412;
  --link-hover: #7c2d12;
  --code-bg: #f5f2eb;
  --code-text: #1c1917;
  --blockquote-bg: #fbf7ef;
  --blockquote-border: #d97706;
}

body {
  font-family: 'Georgia', 'Cambria', 'Times New Roman', Times, serif;
  line-height: 1.8;
  color: var(--text-color);
  background-color: var(--bg-color);
  margin: 0;
  padding: 2.5rem 1rem;
}

.container {
  max-width: 800px;
  margin: 0 auto;
  background-color: var(--container-bg);
  padding: 3.5rem 4rem;
  border-radius: 4px;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05);
  border: 1px solid #e7e5e4;
}

h1, h2, h3, h4, h5, h6 {
  color: var(--heading-color);
  font-family: 'Times New Roman', Georgia, serif;
  font-weight: 700;
  margin-top: 2em;
}

h1 { font-size: 2.4rem; text-align: center; border-bottom: 2px solid #78716c; padding-bottom: 0.8rem; margin-bottom: 2rem; }
h2 { font-size: 1.6rem; border-bottom: 1px solid #d6d3d1; padding-bottom: 0.4rem; }

a { color: var(--link-color); text-decoration: underline; }
a:hover { color: var(--link-hover); }

blockquote {
  font-style: italic;
  border-left: 3px solid var(--blockquote-border);
  margin: 1.8rem 2rem;
  padding-left: 1.2rem;
  color: #44403c;
}

pre {
  background-color: var(--code-bg);
  padding: 1rem;
  border: 1px solid #e7e5e4;
  font-family: 'Courier New', Courier, monospace;
  font-size: 0.85rem;
  overflow-x: auto;
}

code {
  background-color: var(--code-bg);
  padding: 0.1rem 0.3rem;
  font-family: 'Courier New', Courier, monospace;
}

pre code { background-color: transparent; padding: 0; }

table { width: 100%; border-collapse: collapse; margin: 2rem 0; font-size: 0.95rem; }
th, td { border-top: 1px solid #a8a29e; border-bottom: 1px solid #a8a29e; padding: 0.6rem 1rem; text-align: left; }
th { border-bottom: 2px solid #44403c; font-weight: bold; }
hr { border: none; height: 1px; background-color: #a8a29e; margin: 2.5rem 0; }
"""
    ),
    "github-style": ThemeInfo(
        id="github-style",
        name="GitHub Style",
        description="Fiel réplica del diseño Markdown de repositorios GitHub.",
        preview_bg="#ffffff",
        preview_color="#1f2328",
        css="""
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
  font-size: 16px;
  line-height: 1.5;
  color: #1f2328;
  background-color: #f6f8fa;
  margin: 0;
  padding: 2rem 1rem;
}

.container {
  max-width: 880px;
  margin: 0 auto;
  background-color: #ffffff;
  padding: 2.5rem 3rem;
  border-radius: 6px;
  border: 1px solid #d0d7de;
}

h1, h2, h3, h4, h5, h6 {
  margin-top: 24px;
  margin-bottom: 16px;
  font-weight: 600;
  line-height: 1.25;
}

h1 { font-size: 2em; border-bottom: 1px solid #d8dee4; padding-bottom: 0.3em; }
h2 { font-size: 1.5em; border-bottom: 1px solid #d8dee4; padding-bottom: 0.3em; }

a { color: #0969da; text-decoration: none; }
a:hover { text-decoration: underline; }

blockquote {
  padding: 0 1em;
  color: #636c76;
  border-left: 0.25em solid #d0d7de;
  margin: 0 0 16px 0;
}

pre {
  padding: 16px;
  overflow: auto;
  font-size: 85%;
  line-height: 1.45;
  background-color: #f6f8fa;
  border-radius: 6px;
  font-family: ui-monospace, SFMono-Regular, SF Mono, Menlo, Consolas, Liberation Mono, monospace;
}

code {
  padding: .2em .4em;
  margin: 0;
  font-size: 85%;
  white-space: break-spaces;
  background-color: rgba(175,184,193,0.2);
  border-radius: 6px;
  font-family: ui-monospace, SFMono-Regular, SF Mono, Menlo, Consolas, Liberation Mono, monospace;
}

pre code { background-color: transparent; padding: 0; }

table { border-spacing: 0; border-collapse: collapse; margin: 16px 0; width: 100%; }
td, th { padding: 6px 13px; border: 1px solid #d0d7de; }
th { font-weight: 600; background-color: #f6f8fa; }
hr { height: .25em; padding: 0; margin: 24px 0; background-color: #d0d7de; border: 0; }
"""
    ),
    "warm-sepia": ThemeInfo(
        id="warm-sepia",
        name="Warm Sepia",
        description="Tonos cálidos y agradables para reducir la fatiga visual en lecturas largas.",
        preview_bg="#f3ebd7",
        preview_color="#78350f",
        css="""
body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  line-height: 1.75;
  color: #432818;
  background-color: #ede0d4;
  margin: 0;
  padding: 2rem 1rem;
}

.container {
  max-width: 820px;
  margin: 0 auto;
  background-color: #f6f0e8;
  padding: 2.5rem 3rem;
  border-radius: 10px;
  border: 1px solid #ddb892;
  box-shadow: 0 4px 10px rgba(127, 85, 57, 0.08);
}

h1, h2, h3, h4, h5, h6 {
  color: #7f5539;
  font-weight: 700;
  margin-top: 1.8em;
  margin-bottom: 0.8em;
}

h1 { font-size: 2.2rem; border-bottom: 2px solid #b08968; padding-bottom: 0.4rem; }
h2 { font-size: 1.6rem; border-bottom: 1px solid #ddb892; padding-bottom: 0.3rem; }

a { color: #9c6644; text-decoration: underline; font-weight: 600; }
a:hover { color: #7f5539; }

blockquote {
  background-color: #e6ccb2;
  border-left: 4px solid #9c6644;
  margin: 1.5rem 0;
  padding: 1rem 1.25rem;
  border-radius: 0 8px 8px 0;
  color: #432818;
}

pre {
  background-color: #e6ccb2;
  color: #432818;
  padding: 1.25rem;
  border-radius: 8px;
  overflow-x: auto;
  border: 1px solid #ddb892;
  font-family: 'Courier New', Courier, monospace;
}

code {
  background-color: #e6ccb2;
  color: #9c6644;
  padding: 0.2rem 0.4rem;
  border-radius: 4px;
  font-family: monospace;
}

pre code { background-color: transparent; padding: 0; color: inherit; }

table { width: 100%; border-collapse: collapse; margin: 1.5rem 0; }
th, td { border: 1px solid #ddb892; padding: 0.75rem 1rem; }
th { background-color: #e6ccb2; color: #7f5539; }
hr { border: none; height: 1px; background-color: #ddb892; margin: 2rem 0; }
"""
    )
}

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{{ title }}</title>
  <style>
{{ css_styles }}

{{ custom_css }}
  </style>
</head>
<body>
  <main class="container">
{{ content }}
  </main>
</body>
</html>
"""

def render_template(title: str, content: str, theme_id: str, custom_css: Optional[str] = None) -> Tuple[str, str]:
    theme = THEMES.get(theme_id, THEMES["clean-modern"])
    css_styles = theme.css
    user_css = custom_css if custom_css else ""

    full_document = HTML_TEMPLATE.replace("{{ title }}", title) \
                                 .replace("{{ css_styles }}", css_styles) \
                                 .replace("{{ custom_css }}", user_css) \
                                 .replace("{{ content }}", content)

    return content, full_document
