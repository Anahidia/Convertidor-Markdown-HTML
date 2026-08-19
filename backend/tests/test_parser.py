import pytest
from app.parser import MarkdownParser

@pytest.fixture
def parser():
    return MarkdownParser()

def test_parse_headings(parser):
    md = "# Título 1\n## Título 2\n### Título 3"
    html, stats, _ = parser.parse(md)
    assert "<h1>Título 1</h1>" in html
    assert "<h2>Título 2</h2>" in html
    assert "<h3>Título 3</h3>" in html
    assert stats.headings == 3

def test_parse_text_formatting(parser):
    md = "**Negrita** y *Cursiva* y ~~Tachado~~ y ==Resaltado=="
    html, _, _ = parser.parse(md)
    assert "<strong>Negrita</strong>" in html
    assert "<em>Cursiva</em>" in html
    assert "<del>Tachado</del>" in html
    assert "<mark>Resaltado</mark>" in html

def test_parse_code_blocks_protection(parser):
    md = "```python\n# Esto NO debe ser H1\n**Ni negrita**\n```"
    html, stats, _ = parser.parse(md)
    assert '<code class="language-python">' in html
    assert '# Esto NO debe ser H1' in html
    assert '<h1>' not in html
    assert '<strong>' not in html
    assert stats.code_blocks == 1

def test_parse_links_and_images(parser):
    md = "[Google](https://google.com)\n![Logo](https://example.com/logo.png)"
    html, stats, _ = parser.parse(md)
    assert '<a href="https://google.com"' in html
    assert 'Google</a>' in html
    assert '<img src="https://example.com/logo.png" alt="Logo" />' in html
    assert stats.links == 1
    assert stats.images == 1

def test_parse_unordered_lists(parser):
    md = "- Item 1\n- Item 2\n- Item 3"
    html, _, _ = parser.parse(md)
    assert "<ul><li>Item 1</li><li>Item 2</li><li>Item 3</li></ul>" in html

def test_parse_table(parser):
    md = "| Nombre | Rol |\n|---|---|\n| Ariel | Dev |"
    html, _, _ = parser.parse(md)
    assert "<table><thead><tr><th>Nombre</th><th>Rol</th></tr></thead>" in html
    assert "<tbody><tr><td>Ariel</td><td>Dev</td></tr></tbody></table>" in html
