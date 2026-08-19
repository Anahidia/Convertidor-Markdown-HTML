# ⚡ Convertidor de Markdown a HTML (Procesamiento de Texto con Python & Regex)

Un sistema completo de conversión de Markdown a HTML con diseño responsive, impulsado por un motor de **Expresiones Regulares (Regex)** desarrollado desde cero en Python, sistema de plantillas e inyección de CSS, y una interfaz web moderna en **Next.js, React, TypeScript y Tailwind CSS**.

![Demostración](https://img.shields.io/badge/Python-Regex_Engine-blue?style=for-the-badge&logo=python)
![Next.js](https://img.shields.io/badge/Next.js-14_App_Router-black?style=for-the-badge&logo=next.js)
![TailwindCSS](https://img.shields.io/badge/Tailwind-CSS-38bdf8?style=for-the-badge&logo=tailwind-css)

---

## 🌟 Características Destacadas

- **Motor Regex Puro en Python (`re`)**: Parsea encabezados (H1-H6), listas ordenadas y desordenadas, negrita, cursiva, tachado, resaltado, bloques de cita, enlaces, imágenes, reglas horizontales y tablas Markdown sin utilizar librerías de terceros como `markdown` o `mistune`.
- **Protección de Código**: Detecta y protege automáticamente bloques de código fenced (```code```) y código inline (\`code\`) para evitar colisiones con sintaxis Markdown interna.
- **Sistema de Plantillas CSS (Template System)**:
  - Inyección dinámica de plantillas estilizadas: **Clean Modern**, **Dark Cyber**, **Academic Paper**, **GitHub Style**, y **Warm Sepia**.
  - Soporte para **CSS Personalizado**: Permite al usuario escribir e inyectar reglas CSS personalizadas en tiempo real.
- **Regex Inspector Educativo**: Modal interactivo que explica detalladamente cada patrón de Expresiones Regulares utilizado, demostrando el "superpoder" de Regex en procesamiento de texto.
- **Opciones de Exportación**:
  - Exportar documento autónomo `.html` con CSS embebido listo para usar.
  - Copiar código HTML generado al portapapeles.
  - Cargar ejemplos de documentos predefinidos (README, Cheatsheet, Artículo técnico).
  - Cargar archivos `.md` locales desde el disco.
- **Estadísticas en Tiempo Real**: Muestra el tiempo de ejecución del motor Regex en milisegundos, conteo de palabras, caracteres, títulos, enlaces y bloques de código.

---

## 📁 Estructura del Proyecto

```
convertidorHTML/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # API FastAPI (Endpoints /api/convert, /api/themes, /api/export)
│   │   ├── parser.py        # Motor Regex de Markdown a HTML (hand-crafted con re)
│   │   ├── templates.py     # Motor de plantillas e inyección de temas CSS
│   │   └── schemas.py       # Esquemas Pydantic
│   ├── tests/
│   │   └── test_parser.py   # Pruebas unitarias de Pytest para el motor Regex
│   ├── requirements.txt
│   └── run.py               # Script para iniciar el backend
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── page.tsx     # Editor e interfaz split view Next.js
│   │   │   ├── layout.tsx
│   │   │   └── globals.css
│   │   ├── components/
│   │   │   ├── Header.tsx           # Barra superior y exportación
│   │   │   ├── MarkdownEditor.tsx   # Editor con barra de atajos de sintaxis
│   │   │   ├── PreviewPane.tsx      # Vista previa renderizada y visor HTML
│   │   │   ├── TemplateSelector.tsx # Selector de temas y CSS personalizado
│   │   │   ├── RegexInspector.tsx   # Inspección de Expresiones Regulares
│   │   │   └── StatsBadge.tsx       # Muestra tiempo de Regex y métricas
│   │   ├── lib/
│   │   │   ├── api.ts
│   │   │   └── presets.ts
│   │   └── types/
│   │       └── converter.ts
│   ├── package.json
│   ├── tailwind.config.ts
│   └── tsconfig.json
└── README.md
```

---

## 🚀 Guía de Instalación y Ejecución

### 1. Iniciar Backend (Python FastAPI)

```bash
# Navegar a la carpeta backend
cd backend

# Instalar dependencias
py -m pip install -r requirements.txt

# Ejecutar pruebas unitarias de Regex
py -m pytest tests/

# Iniciar servidor backend
py run.py
```
El servidor backend se iniciará en `http://127.0.0.1:8000`.

### 2. Iniciar Frontend (Next.js)

```bash
# Navegar a la carpeta frontend
cd frontend

# Instalar dependencias
npm install

# Iniciar en modo desarrollo
npm run dev
```
La aplicación web estará disponible en `http://localhost:3000`.

---

## 🧪 Pruebas Automatizadas

El proyecto incluye 6 pruebas unitarias integradas en `backend/tests/test_parser.py` para garantizar que el motor Regex maneje correctamente la conversión y protección de código:

```bash
py -m pytest backend/tests
```
