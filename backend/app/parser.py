import re
import html
import time
from typing import Tuple, Dict, Any, List
from app.schemas import DocumentStats, RegexPatternInfo

# List of regex patterns with educational metadata for the Regex Inspector
PATTERNS_METADATA: List[RegexPatternInfo] = [
    RegexPatternInfo(
        name="Bloques de Código Fenced",
        pattern=r"```(\w*)\n([\s\S]*?)```",
        description="Captura bloques de código delimitados por tres comillas invertidas (```), identificando opcionalmente el lenguaje.",
        example_before="```python\nprint('Hola Mundo')\n```",
        example_after="<pre><code class=\"language-python\">print('Hola Mundo')</code></pre>"
    ),
    RegexPatternInfo(
        name="Código en Línea",
        pattern=r"`([^`]+)`",
        description="Captura fragmentos de código dentro del texto delimitados por una sola comilla invertida.",
        example_before="Usa el comando `python main.py` aquí.",
        example_after="Usa el comando <code>python main.py</code> aquí."
    ),
    RegexPatternInfo(
        name="Encabezados (H1 a H6)",
        pattern=r"^(#{1,6})\s+(.+)$",
        description="Detecta líneas que comienzan con entre 1 y 6 caracteres '#' seguidos de espacio para generar <h1> a <h6>.",
        example_before="# Título Principal\n### Subtítulo",
        example_after="<h1>Título Principal</h1>\n<h3>Subtítulo</h3>"
    ),
    RegexPatternInfo(
        name="Reglas Horizontales",
        pattern=r"^[ \t]*(\*|\-|_){3,}[ \t]*$",
        description="Identifica una línea compuesta únicamente por 3 o más guiones, asteriscos o guiones bajos.",
        example_before="---",
        example_after="<hr />"
    ),
    RegexPatternInfo(
        name="Bloques de Cita (Blockquote)",
        pattern=r"^(?:>[ \t]?(.*)(?:\n|$))+",
        description="Captura líneas consecutivas que inician con '>' para envolverlas en una etiqueta <blockquote>.",
        example_before="> Esta es una cita célebre\n> Continuación de la cita",
        example_after="<blockquote>Esta es una cita célebre<br>Continuación de la cita</blockquote>"
    ),
    RegexPatternInfo(
        name="Imágenes",
        pattern=r"!\[([^\]]*)\]\(([^\"'\s\)]+)(?:\s+[\"']([^\"']+)[\"'])?\)",
        description="Captura sintaxis de imágenes ![texto alt](url \"título opcional\").",
        example_before="![Logo](https://example.com/logo.png \"Mi Logo\")",
        example_after="<img src=\"https://example.com/logo.png\" alt=\"Logo\" title=\"Mi Logo\" />"
    ),
    RegexPatternInfo(
        name="Enlaces Hipertexto",
        pattern=r"(?<!!)\[([^\]]+)\]\(([^\"'\s\)]+)(?:\s+[\"']([^\"']+)[\"'])?\)",
        description="Captura enlaces del tipo [texto](url \"título opcional\").",
        example_before="[Ir a Google](https://google.com)",
        example_after="<a href=\"https://google.com\">Ir a Google</a>"
    ),
    RegexPatternInfo(
        name="Negrita y Cursiva Combinada",
        pattern=r"(\*\*\*|___)(.*?)\1",
        description="Coincide con texto entre tres asteriscos o tres guiones bajos (***texto***).",
        example_before="***Texto muy importante***",
        example_after="<strong><em>Texto muy importante</em></strong>"
    ),
    RegexPatternInfo(
        name="Texto en Negrita",
        pattern=r"(\*\*|__)(.*?)\1",
        description="Coincide con texto entre dos asteriscos o dos guiones bajos (**texto**).",
        example_before="**Texto en negrita**",
        example_after="<strong>Texto en negrita</strong>"
    ),
    RegexPatternInfo(
        name="Texto en Cursiva",
        pattern=r"(\*|_)(.*?)\1",
        description="Coincide con texto envuelto en un asterisco o guion bajo (*texto*).",
        example_before="*Texto en cursiva*",
        example_after="<em>Texto en cursiva</em>"
    ),
    RegexPatternInfo(
        name="Texto Tachado",
        pattern=r"~~(.*?)~~",
        description="Detecta texto encerrado entre dos virgulillas (~~texto~~).",
        example_before="~~Texto obsoleto~~",
        example_after="<del>Texto obsoleto</del>"
    ),
    RegexPatternInfo(
        name="Texto Resaltado (Mark)",
        pattern=r"==(.*?)==",
        description="Detecta texto encerrado entre dos signos igual (==texto==).",
        example_before="==Texto destacado==",
        example_after="<mark>Texto destacado</mark>"
    ),
    RegexPatternInfo(
        name="Listas Desordenadas",
        pattern=r"^[ \t]*[\*\-\+][ \t]+(.+)$",
        description="Detecta ítems de listas marcados con '-', '*' o '+'.",
        example_before="- Primer elemento\n- Segundo elemento",
        example_after="<ul><li>Primer elemento</li><li>Segundo elemento</li></ul>"
    ),
    RegexPatternInfo(
        name="Listas Ordenadas",
        pattern=r"^[ \t]*\d+\.[ \t]+(.+)$",
        description="Detecta ítems de listas numeradas (ej: 1. Elemento).",
        example_before="1. Paso Uno\n2. Paso Dos",
        example_after="<ol><li>Paso Uno</li><li>Paso Dos</li></ol>"
    ),
    RegexPatternInfo(
        name="Tablas Markdown",
        pattern=r"\|(.+)\|",
        description="Identifica filas de tablas delimitadas por barras verticales y procesa encabezados y datos.",
        example_before="| Nombre | Edad |\n|---|---|\n| Ariel | 25 |",
        example_after="<table><thead><tr><th>Nombre</th><th>Edad</th></tr></thead>...</table>"
    )
]

class MarkdownParser:
    """
    Parser manual de Markdown a HTML utilizando únicamente expresiones regulares (re).
    """

    def __init__(self):
        self.code_blocks: List[Tuple[str, str]] = []
        self.inline_codes: List[str] = []

    def parse(self, text: str) -> Tuple[str, DocumentStats, float]:
        start_time = time.perf_counter()
        self.code_blocks = []
        self.inline_codes = []

        # 1. Recopilar estadísticas iniciales del documento original
        stats = self._calculate_stats(text)

        # Standardize line endings
        text = text.replace('\r\n', '\n').replace('\r', '\n')

        # 2. Extraer y proteger bloques de código de tres comillas (Fenced Code Blocks)
        text = self._extract_code_blocks(text)

        # 3. Extraer y proteger código en línea (`code`)
        text = self._extract_inline_code(text)

        # 4. Escapar entidades HTML en el texto restante para prevenir XSS/corrupción de tags
        text = self._escape_html(text)

        # 5. Parsear tablas
        text = self._parse_tables(text)

        # 6. Parsear bloques de citas (Blockquotes)
        text = self._parse_blockquotes(text)

        # 7. Parsear Reglas Horizontales (<hr />)
        text = self._parse_horizontal_rules(text)

        # 8. Parsear Encabezados (# H1 - ###### H6)
        text = self._parse_headings(text)

        # 9. Parsear Listas (Ordenadas y Desordenadas)
        text = self._parse_lists(text)

        # 10. Parsear Párrafos y Bloques
        text = self._parse_paragraphs(text)

        # 11. Parsear elementos Inline (Enlaces, Imágenes, Formatos de texto)
        text = self._parse_inline_elements(text)

        # 12. Restaurar código en línea y bloques de código
        text = self._restore_inline_code(text)
        text = self._restore_code_blocks(text)

        execution_time_ms = round((time.perf_counter() - start_time) * 1000, 2)
        return text, stats, execution_time_ms

    def _calculate_stats(self, text: str) -> DocumentStats:
        words = len(re.findall(r'\w+', text))
        chars = len(text)
        lines = len(text.splitlines())
        headings = len(re.findall(r'^(#{1,6})\s+(.+)$', text, flags=re.MULTILINE))
        links = len(re.findall(r"""(?<!!)\[([^\]]+)\]\(([^"'\s\)]+)(?:\s+["']([^"']+)["'])?\)""", text))
        images = len(re.findall(r"""!\[([^\]]*)\]\(([^"'\s\)]+)(?:\s+["']([^"']+)["'])?\)""", text))
        code_blocks = len(re.findall(r'```[\s\S]*?```', text))

        return DocumentStats(
            words=words,
            characters=chars,
            lines=lines,
            headings=headings,
            links=links,
            images=images,
            code_blocks=code_blocks
        )

    def _extract_code_blocks(self, text: str) -> str:
        def replacer(match):
            lang = match.group(1).strip()
            code_content = match.group(2)
            idx = len(self.code_blocks)
            self.code_blocks.append((lang, code_content))
            return f"\x1aCODEBLOCK_{idx}\x1a"

        pattern = r"```(\w*)\n([\s\S]*?)```"
        return re.sub(pattern, replacer, text)

    def _extract_inline_code(self, text: str) -> str:
        def replacer(match):
            code_content = match.group(1)
            idx = len(self.inline_codes)
            self.inline_codes.append(code_content)
            return f"\x1aINLINECODE_{idx}\x1a"

        pattern = r"`([^`]+)`"
        return re.sub(pattern, replacer, text)

    def _escape_html(self, text: str) -> str:
        # Prevenir problemas con < y > que no forman parte de los tokens
        # Solo escapamos < y > que no pertenezcan a nuestros marcadores \x1a
        parts = text.split('\x1a')
        for i in range(0, len(parts), 2):
            parts[i] = parts[i].replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        return '\x1a'.join(parts)

    def _parse_headings(self, text: str) -> str:
        def replacer(match):
            level = len(match.group(1))
            title_text = match.group(2).strip()
            return f"<h{level}>{title_text}</h{level}>"

        pattern = r"^(#{1,6})[ \t]+(.+)$"
        return re.sub(pattern, replacer, text, flags=re.MULTILINE)

    def _parse_horizontal_rules(self, text: str) -> str:
        pattern = r"^[ \t]*(\*|\-|_){3,}[ \t]*$"
        return re.sub(pattern, "<hr />", text, flags=re.MULTILINE)

    def _parse_blockquotes(self, text: str) -> str:
        lines = text.split('\n')
        new_lines = []
        in_quote = False
        quote_buffer = []

        for line in lines:
            match = re.match(r'^[ \t]*>[ \t]?(.*)$', line)
            if match:
                in_quote = True
                quote_buffer.append(match.group(1))
            else:
                if in_quote:
                    quote_content = "<br>".join(quote_buffer)
                    new_lines.append(f"<blockquote>{quote_content}</blockquote>")
                    quote_buffer = []
                    in_quote = False
                new_lines.append(line)

        if in_quote:
            quote_content = "<br>".join(quote_buffer)
            new_lines.append(f"<blockquote>{quote_content}</blockquote>")

        return '\n'.join(new_lines)

    def _parse_lists(self, text: str) -> str:
        lines = text.split('\n')
        result = []
        current_list_type = None  # 'ul' or 'ol'
        list_items = []

        def flush_list():
            nonlocal current_list_type, list_items
            if not current_list_type:
                return ""
            items_html = "".join([f"<li>{item}</li>" for item in list_items])
            tag = current_list_type
            res = f"<{tag}>{items_html}</{tag}>"
            current_list_type = None
            list_items = []
            return res

        for line in lines:
            ul_match = re.match(r'^[ \t]*[\*\-\+][ \t]+(.+)$', line)
            ol_match = re.match(r'^[ \t]*\d+\.[ \t]+(.+)$', line)

            if ul_match:
                if current_list_type == 'ol':
                    result.append(flush_list())
                current_list_type = 'ul'
                list_items.append(ul_match.group(1).strip())
            elif ol_match:
                if current_list_type == 'ul':
                    result.append(flush_list())
                current_list_type = 'ol'
                list_items.append(ol_match.group(1).strip())
            else:
                if current_list_type:
                    result.append(flush_list())
                result.append(line)

        if current_list_type:
            result.append(flush_list())

        return '\n'.join(result)

    def _parse_tables(self, text: str) -> str:
        lines = text.split('\n')
        new_lines = []
        i = 0
        n = len(lines)

        while i < n:
            line = lines[i]
            # Check if line looks like a table row
            if line.strip().startswith('|') and line.strip().endswith('|') and i + 1 < n:
                next_line = lines[i+1]
                # Check delimiter row | --- | --- |
                if re.match(r'^[ \t]*\|[ \t]*:?-+:?[ \t]*(\|[ \t]*:?-+:?[ \t]*)+\|[ \t]*$', next_line):
                    # It's a table!
                    headers = [c.strip() for c in line.strip().strip('|').split('|')]
                    header_html = "<tr>" + "".join([f"<th>{h}</th>" for h in headers]) + "</tr>"
                    
                    rows_html = []
                    i += 2  # skip header and delimiter
                    while i < n and lines[i].strip().startswith('|') and lines[i].strip().endswith('|'):
                        cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                        row_cells = "".join([f"<td>{c}</td>" for c in cells])
                        rows_html.append(f"<tr>{row_cells}</tr>")
                        i += 1

                    table_html = f"<table><thead>{header_html}</thead><tbody>{''.join(rows_html)}</tbody></table>"
                    new_lines.append(table_html)
                    continue
            new_lines.append(line)
            i += 1

        return '\n'.join(new_lines)

    def _parse_paragraphs(self, text: str) -> str:
        blocks = re.split(r'\n\s*\n', text)
        processed_blocks = []

        block_tags = (
            '<h1', '<h2', '<h3', '<h4', '<h5', '<h6',
            '<ul', '<ol', '<blockquote', '<hr', '<table', '<pre'
        )

        for block in blocks:
            b_stripped = block.strip()
            if not b_stripped:
                continue
            if b_stripped.startswith(block_tags) or b_stripped.startswith('\x1aCODEBLOCK'):
                processed_blocks.append(b_stripped)
            else:
                # Reemplazar saltos simples de línea con espacios o <br/>
                p_content = b_stripped.replace('\n', ' ')
                processed_blocks.append(f"<p>{p_content}</p>")

        return '\n\n'.join(processed_blocks)

    def _parse_inline_elements(self, text: str) -> str:
        # Imágenes: ![alt](url "title") o ![alt](url)
        img_pattern = r"""!\[([^\]]*)\]\(([^"'\s\)]+)(?:\s+["']([^"']+)["'])?\)"""
        def img_repl(m):
            alt = m.group(1)
            src = m.group(2)
            title = m.group(3)
            title_attr = f' title="{title}"' if title else ''
            return f'<img src="{src}" alt="{alt}"{title_attr} />'
        text = re.sub(img_pattern, img_repl, text)

        # Enlaces: [text](url "title") o [text](url)
        link_pattern = r"""(?<!!)\[([^\]]+)\]\(([^"'\s\)]+)(?:\s+["']([^"']+)["'])?\)"""
        def link_repl(m):
            label = m.group(1)
            url = m.group(2)
            title = m.group(3)
            title_attr = f' title="{title}"' if title else ''
            return f'<a href="{url}"{title_attr} target="_blank" rel="noopener noreferrer">{label}</a>'
        text = re.sub(link_pattern, link_repl, text)

        # Formato de Texto: Negrita + Cursiva (*** o ___)
        text = re.sub(r'(\*\*\*|___)(.*?)\1', r'<strong><em>\2</em></strong>', text)

        # Negrita (** o __)
        text = re.sub(r'(\*\*|__)(.*?)\1', r'<strong>\2</strong>', text)

        # Cursiva (* o _)
        text = re.sub(r'(\*|_)(.*?)\1', r'<em>\2</em>', text)

        # Tachado (~~)
        text = re.sub(r'~~(.*?)~~', r'<del>\1</del>', text)

        # Resaltado (==)
        text = re.sub(r'==(.*?)==', r'<mark>\1</mark>', text)

        return text

    def _restore_inline_code(self, text: str) -> str:
        for idx, code_str in enumerate(self.inline_codes):
            escaped_code = html.escape(code_str)
            placeholder = f"\x1aINLINECODE_{idx}\x1a"
            text = text.replace(placeholder, f"<code>{escaped_code}</code>")
        return text

    def _restore_code_blocks(self, text: str) -> str:
        for idx, (lang, code_str) in enumerate(self.code_blocks):
            escaped_code = html.escape(code_str)
            lang_attr = f' class="language-{lang}"' if lang else ''
            code_html = f'<pre><code{lang_attr}>{escaped_code}</code></pre>'
            placeholder = f"\x1aCODEBLOCK_{idx}\x1a"
            text = text.replace(placeholder, code_html)
        return text
