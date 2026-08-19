from pydantic import BaseModel, Field
from typing import List, Optional

class ConversionRequest(BaseModel):
    markdown: str = Field(..., description="Contenido en formato Markdown a convertir")
    theme: str = Field("clean-modern", description="ID de la plantilla CSS a utilizar")
    custom_css: Optional[str] = Field(None, description="CSS personalizado opcional para inyectar")
    title: Optional[str] = Field("Documento Convertido", description="Título de la página HTML")

class DocumentStats(BaseModel):
    words: int
    characters: int
    lines: int
    headings: int
    links: int
    images: int
    code_blocks: int

class RegexPatternInfo(BaseModel):
    name: str
    pattern: str
    description: str
    example_before: str
    example_after: str

class ConversionResponse(BaseModel):
    html_content: str
    full_document: str
    theme: str
    execution_time_ms: float
    stats: DocumentStats
    patterns_used: List[RegexPatternInfo]

class ThemeInfo(BaseModel):
    id: str
    name: str
    description: str
    css: str
    preview_bg: str
    preview_color: str
