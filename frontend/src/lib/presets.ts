export interface Preset {
  id: string;
  name: string;
  markdown: string;
}

export const MARKDOWN_PRESETS: Preset[] = [
  {
    id: 'demo-completo',
    name: 'Demostración Completa',
    markdown: `# Convertidor de Markdown a HTML (Regex Power ⚡)

Bienvenido a la herramienta de **procesamiento de texto** que demuestra la potencia de las **Expresiones Regulares (Regex)** en Python.

---

## 🚀 Características Principales

1. **Parser Regex Personalizado**: Sin dependencias externas de markdown.
2. **Sistema de Plantillas CSS**: Inyección dinámica de temas.
3. **Alto Rendimiento**: Conversión instantánea en milisegundos.

---

## 📝 Formatos de Texto

Puedes usar formato **negrita**, *cursiva*, ***negrita y cursiva***, ==resaltado== o ~~tachado~~.

> "El verdadero superpoder en la programación no es escribir más código, sino saber usar Expresiones Regulares con precisión."

---

## 💻 Código de Ejemplo

Bloque de código en Python:

\`\`\`python
import re

def parse_heading(line: str) -> str:
    # Regex para detectar encabezados H1-H6
    match = re.match(r'^(#{1,6})\\s+(.+)$', line)
    if match:
        level = len(match.group(1))
        title = match.group(2)
        return f"<h{level}>{title}</h{level}>"
    return line

print(parse_heading("# Hola Regex"))
\`\`\`

Y código en línea: usa el comando \`py -m pytest\` para ejecutar las pruebas.

---

## 📊 Tabla de Comparación de Rendimiento

| Motor de Parseo | Tipo de Implementación | Velocidad | Complejidad |
|---|---|---|---|
| Python \`re\` Regex | Manual / Sin dependencias | < 1 ms | Alta (Interesante) |
| Librerías Standard | Parser AST / Lexer | 2-5 ms | Media |

---

## 📌 Listas de Ejemplo

### Lista Desordenada
- Encabezados dinámicos (\`#\` a \`######\`)
- Formato inline (negrita, cursiva, enlaces)
- Bloques protegidos contra inyección

### Lista Ordenada
1. Redacta tu documento en Markdown a la izquierda.
2. Selecciona la plantilla CSS que mejor se adapte.
3. Exporta el archivo \`.html\` listo para usar.

---

## 🔗 Enlaces e Imágenes

Visita la documentación oficial de [Python Regex](https://docs.python.org/3/library/re.html "Python re Module") para aprender más.

![Representación Visual](https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=600&auto=format&fit=crop "Código en pantalla")
`
  },
  {
    id: 'cheatsheet',
    name: 'Guía Rápida (Cheatsheet)',
    markdown: `# Guía Rápida de Sintaxis Markdown

## Sintaxis Básica

# Encabezado 1
## Encabezado 2
### Encabezado 3

**Negrita**: \`**texto**\`
*Cursiva*: \`*texto*\`
~~Tachado~~: \`~~texto~~\`
==Resaltado==: \`==texto==\`

## Elementos de Bloque

> Cita de ejemplo en Markdown

- Elemento de lista 1
- Elemento de lista 2

1. Primer paso
2. Segundo paso

---

## Enlaces e Imágenes
[Texto del Enlace](https://example.com)
![Texto Alternativo](https://via.placeholder.com/150)
`
  },
  {
    id: 'articulo-tecnico',
    name: 'Artículo Técnico',
    markdown: `# La Magia de las Expresiones Regulares en Procesamiento de Texto

Las **Expresiones Regulares (Regex)** permiten manipular cadenas de texto complejas con patrones concisos.

## ¿Por qué usar Regex para un Parser Markdown?

- **Eficiencia**: Coincidencias directas con algoritmos optimizados en C dentro de Python.
- **Portabilidad**: Funciona con la biblioteca estándar \`re\` sin instalar paquetes pesados.
- **Flexibilidad**: Posibilidad de crear motores de plantillas y transformaciones personalizadas.

> "Aprender Regex es la inversión con mayor retorno por hora en la carrera de un desarrollador."
`
  }
];
