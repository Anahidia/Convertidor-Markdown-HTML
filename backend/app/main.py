from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
from typing import List

from app.schemas import (
    ConversionRequest,
    ConversionResponse,
    ThemeInfo,
    RegexPatternInfo
)
from app.parser import MarkdownParser, PATTERNS_METADATA
from app.templates import THEMES, render_template

app = FastAPI(
    title="Convertidor de Markdown a HTML (Regex Engine API)",
    description="API para conversión de Markdown a HTML utilizando un motor basado puramente en Expresiones Regulares.",
    version="1.0.0"
)

# Configurar CORS para permitir comunicación con Next.js
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

parser = MarkdownParser()

@app.get("/health")
def health_check():
    return {"status": "ok", "engine": "Python re (Regex)"}

@app.get("/api/themes", response_model=List[ThemeInfo])
def get_themes():
    """Obtiene la lista de temas CSS disponibles."""
    return list(THEMES.values())

@app.get("/api/regex-patterns", response_model=List[RegexPatternInfo])
def get_regex_patterns():
    """Obtiene las expresiones regulares utilizadas con fines didácticos e inspección."""
    return PATTERNS_METADATA

@app.post("/api/convert", response_model=ConversionResponse)
def convert_markdown(req: ConversionRequest):
    """Convierte texto en Markdown a HTML utilizando Regex e inyecta la plantilla CSS elegida."""
    html_content, stats, execution_time = parser.parse(req.markdown)
    _, full_document = render_template(
        title=req.title or "Documento Convertido",
        content=html_content,
        theme_id=req.theme,
        custom_css=req.custom_css
    )

    return ConversionResponse(
        html_content=html_content,
        full_document=full_document,
        theme=req.theme,
        execution_time_ms=execution_time,
        stats=stats,
        patterns_used=PATTERNS_METADATA
    )

@app.post("/api/export")
def export_html(req: ConversionRequest):
    """Genera y descarga un archivo .html completo listo para guardar."""
    html_content, stats, _ = parser.parse(req.markdown)
    _, full_document = render_template(
        title=req.title or "Documento Convertido",
        content=html_content,
        theme_id=req.theme,
        custom_css=req.custom_css
    )
    
    filename = f"documento_{req.theme}.html"
    return Response(
        content=full_document,
        media_type="text/html",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'}
    )
