#!/usr/bin/env python3
"""
Genera ENTREGABLE_3_FINAL.docx
===============================
Documento profesional del Módulo de Gestión Financiera y Contable (ERP)
Curso: Taller de Procesos ERP – UNAJ
Docente: M.Sc. Juan Carlos Pinto Larico

Correcciones aplicadas:
1. Se eliminó la sección 1.1 "Tecnologías empleadas para la construcción del documento"
2. Se reemplazó toda referencia "WPF"/"Windows Presentation Foundation" por "Windows Forms"/"WinForms"
3. Limpieza profunda de celdas de tablas: elimina <br>, <br>+, **, +, convierte negritas markdown en reales
4. Saltos de línea limpios con múltiples runs en celdas de python-docx

Requisitos:
    pip install python-docx

Uso:
    python generar_entregable_3.py
"""

import os, re
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml, OxmlElement


# ─── CONFIGURACIÓN ───────────────────────────────────────────────────────────

BASE = "/home/elias/unaj/calidad/apaquarto/materiaU/ERP"
DIAG_DIR = os.path.join(BASE, "diagramas_plantuml")
OUT_DIR = os.path.join(BASE, "output")
DOCX_OUT = os.path.join(OUT_DIR, "entregable_4_final.docx")
IMG_UNAJ = os.path.join(BASE, "UNAJ.png")
IMG_SISTEMAS = os.path.join(BASE, "SISTEMAS.jpg.jpeg")

AZUL_OSCURO   = RGBColor(0x1F, 0x5C, 0x99)
AZUL_CLARO    = RGBColor(0x2E, 0x74, 0xB5)
GRIS_TEXTO    = RGBColor(0x33, 0x33, 0x33)
GRIS_CLARO    = RGBColor(0x60, 0x60, 0x60)
BLANCO        = RGBColor(0xFF, 0xFF, 0xFF)
NEGRO         = RGBColor(0x00, 0x00, 0x00)

# Mapeo de diagramas: keyword en el texto → archivo PNG (PlantUML generados)
DIAGRAM_MAP = [
    # 8.1 Alvis
    (r"8\.1\.1\s+Diagrama de Casos de Uso.*?Sprint / Analista", "alvis_casos_uso.png"),
    (r"8\.1\.2\s+Diagrama de Clases.*?Artefactos del Sprint", "alvis_clases.png"),
    (r"8\.1\.3\s+Diagrama de Secuencia.*?Levantamiento de Requisitos", "alvis_secuencia.png"),
    (r"8\.1\.4\s+Diagrama de Objetos.*?Sprint 0", "alvis_objetos.png"),
    (r"8\.1\.5\s+Diagrama de Actividad.*?Sprint 0", "alvis_actividad.png"),
    # 8.2 Elias
    (r"8\.2\.1\s+Diagrama de Casos de Uso.*?Backend", "elias_casos_uso.png"),
    (r"8\.2\.2\s+Diagrama de Clases.*?Backend", "elias_clases.png"),
    (r"8\.2\.3\s+Diagrama de Secuencia.*?Autenticación JWT", "elias_secuencia.png"),
    (r"8\.2\.4\s+Diagrama de Objetos.*?Backend", "elias_objetos.png"),
    (r"8\.2\.5\s+Diagrama de Componentes.*?Backend", "elias_componentes.png"),
    # 8.3 Luis
    (r"8\.3\.1\s+Diagrama de Casos de Uso.*?Interfaz de Usuario", "luis_casos_uso.png"),
    (r"8\.3\.2\s+Diagrama de Clases.*?MVVM", "luis_clases.png"),
    (r"8\.3\.3\s+Diagrama de Secuencia.*?Flujo de Pantallas", "luis_secuencia.png"),
    (r"8\.3\.4\s+Diagrama de Objetos.*?WinForms", "luis_objetos.png"),
    (r"8\.3\.5\s+Diagrama de Estados.*?Navegación", "luis_estados.png"),
    # 8.4 Edison
    (r"8\.4\.1\s+Diagrama de Casos de Uso.*?Base de Datos", "edison_casos_uso.png"),
    (r"8\.4\.2\s+Diagrama de Clases.*?Esquema de Base de Datos", "edison_clases.png"),
    (r"8\.4\.3\s+Diagrama de Secuencia.*?Migración", "edison_secuencia.png"),
    (r"8\.4\.4\s+Diagrama de Objetos.*?Base de Datos", "edison_objetos.png"),
    (r"8\.4\.5\s+Normalización de Base de Datos", "edison_objetos.png"),
    # Diagramas generales (sección final)
    (r"Diagrama de Casos de Uso.*?Módulo ERP", "general_casos_uso.png"),
    (r"Diagrama de Clases.*?Módulo ERP", "general_clases.png"),
    (r"Diagrama de Secuencia.*?Cálculo de Planilla Mensual", "general_secuencia_planilla.png"),
    (r"Diagrama Entidad.*?Relaciones", "general_entidad_relacion.png"),
    (r"Diagrama de Objetos.*?Módulo Gestión", "general_objetos.png"),
]


# ─── LIMPIEZA PROFUNDA DE CELDAS ─────────────────────────────────────────────

def clean_cell_text(raw_text):
    """
    Limpia profundamente el texto de una celda eliminando:
    - Etiquetas HTML (<br>, <br/>, </br>)
    - Símbolos de suma asociados a <br> (<br>+)
    - `backticks` de Markdown
    - Símbolos + sobrantes al inicio de línea
    
    IMPORTANTE: NO elimina **..** (dobles asteriscos) porque estos
    se procesan por separado en parse_cell_with_bold() para convertir
    en negrita real de python-docx.
    """
    # Eliminar etiquetas HTML (<br> → salto de línea)
    text = re.sub(r'<br\s*/?>', '\n', raw_text)
    text = re.sub(r'</br>', '', text)
    # Eliminar <br>+ (br seguido de +)
    text = re.sub(r'<br\s*/?>\s*\+', '\n', text)
    # Eliminar + sobrantes al inicio de línea (después de nueva línea)
    text = re.sub(r'\n\s*\+', '\n', text)
    # Eliminar + al inicio del texto
    text = re.sub(r'^\s*\+', '', text)
    # Eliminar asteriscos simples (NO dobles) - preserva ** para bold
    text = re.sub(r'(?<!\*)\*(?!\*)', '', text)
    # Eliminar backticks
    text = text.replace('`', '')
    # Normalizar espacios múltiples (pero preservar dobles asteriscos)
    text = re.sub(r'(?<!\*)\s{2,}(?!\*)', ' ', text)
    # Eliminar líneas vacías al inicio/final
    text = text.strip()
    return text


def parse_cell_with_bold(text):
    """
    Parsea texto que puede tener **nombre** para convertir en runs con negrita.
    
    Ejemplo: "**PlanillaController** | - _service: IPlanillaService"
    -> Run bold("PlanillaController") + Run normal(" | - _service: IPlanillaService")
    
    También maneja saltos de línea \n para crear múltiples párrafos o runs.
    """
    # Dividir por saltos de línea
    lines = text.split('\n')
    parsed_lines = []
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Parsear segmentos con **...** 
        segments = []
        last_end = 0
        for m in re.finditer(r'\*\*([^*]+)\*\*', line):
            # Texto antes del bold
            if m.start() > last_end:
                segments.append((line[last_end:m.start()], False))
            # Texto bold
            segments.append((m.group(1), True))
            last_end = m.end()
        # Texto restante después del último bold
        if last_end < len(line):
            segments.append((line[last_end:], False))
        if not segments:
            segments.append((line, False))
        parsed_lines.append(segments)
    
    return parsed_lines


def format_cell_rich(cell, raw_text, size=9, color=GRIS_TEXTO, align=WD_ALIGN_PARAGRAPH.LEFT):
    """
    Formatea una celda con limpieza profunda:
    - Limpia etiquetas HTML, ++, **, etc.
    - Convierte **Clase** en negrita real
    - Convierte <br> en saltos de línea reales (múltiples runs)
    """
    # 1. Limpieza del texto crudo
    cleaned = clean_cell_text(raw_text)
    
    # 2. Parsear en segmentos con bold
    parsed_lines = parse_cell_with_bold(cleaned)
    
    # 3. Construir la celda
    cell.text = ""
    
    for line_idx, segments in enumerate(parsed_lines):
        if line_idx == 0:
            p = cell.paragraphs[0]
        else:
            p = cell.add_paragraph()
        
        p.alignment = align
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = Pt(12)
        
        for text_seg, is_bold in segments:
            text_seg = text_seg.strip()
            if not text_seg:
                continue
            # NOTA: Los ** ya fueron consumidos por parse_cell_with_bold(),
            # y clean_cell_text() preserva ** para ese propósito.
            # Solo eliminamos backticks y asteriscos simples residuales.
            text_seg = text_seg.replace('`', '')
            run = p.add_run(text_seg)
            run.font.size = Pt(size)
            run.font.name = "Calibri"
            run.font.color.rgb = color
            run.bold = is_bold


# ─── FUNCIONES AUXILIARES ────────────────────────────────────────────────────

def set_cell_shading(cell, color_hex):
    """Aplica color de fondo a una celda."""
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), color_hex)
    shading.set(qn("w:val"), "clear")
    cell._tc.get_or_add_tcPr().append(shading)

def set_cell_border(cell, **kwargs):
    """Configura bordes de celda."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for edge, val in kwargs.items():
        element = OxmlElement(f"w:{edge}")
        element.set(qn("w:val"), val.get("val", "single"))
        element.set(qn("w:sz"), val.get("sz", "4"))
        element.set(qn("w:color"), val.get("color", "000000"))
        element.set(qn("w:space"), "0")
        tcBorders.append(element)
    tcPr.append(tcBorders)

def format_cell(cell, text, bold=False, size=9, color=GRIS_TEXTO, align=WD_ALIGN_PARAGRAPH.LEFT):
    """Formatea una celda de tabla (versión simple sin limpieza profunda)."""
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = Pt(12)
    run = p.add_run(str(text))
    run.font.size = Pt(size)
    run.font.name = "Calibri"
    run.font.color.rgb = color
    run.bold = bold

def add_styled_table(doc, headers, rows, col_widths=None):
    """Agrega una tabla con estilo profesional y limpieza profunda de celdas."""
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"

    # Header row
    for j, h in enumerate(headers):
        cell = t.rows[0].cells[j]
        set_cell_shading(cell, "1F5C99")
        format_cell(cell, h, bold=True, size=8, color=BLANCO, align=WD_ALIGN_PARAGRAPH.CENTER)

    # Data rows - con limpieza profunda
    for r_idx, row_data in enumerate(rows):
        rc = t.add_row().cells
        for c_idx, val in enumerate(row_data):
            if c_idx < len(rc):
                bg = "F2F7FB" if r_idx % 2 == 0 else "FFFFFF"
                set_cell_shading(rc[c_idx], bg)
                # Usar formateo rico con limpieza profunda
                format_cell_rich(rc[c_idx], val, size=8, color=GRIS_TEXTO)
                if col_widths and c_idx < len(col_widths):
                    rc[c_idx].width = Cm(col_widths[c_idx])

    doc.add_paragraph()  # espacio post-tabla
    return t

def add_paragraph_clean(doc, text, style="Normal", size=11, bold=False, italic=False,
                        color=GRIS_TEXTO, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
                        space_before=0, space_after=6, first_line_indent=None):
    """Agrega un párrafo limpio (sin marcas markdown)."""
    # Limpiar marcas markdown residuales
    text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
    text = re.sub(r'\*([^*]+)\*', r'\1', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    text = text.replace('**', '').replace('*', '').replace('`', '')
    # Limpiar fórmulas $$ ... $$
    text = re.sub(r'\$\$[^$]+\$\$', '', text)
    # Limpiar etiquetas HTML residuales
    text = re.sub(r'<br\s*/?>', ' ', text)
    text = re.sub(r'</?[a-zA-Z]+[^>]*>', '', text)

    if not text.strip():
        return doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if first_line_indent:
        p.paragraph_format.first_line_indent = Cm(first_line_indent)

    run = p.add_run(text.strip())
    run.font.size = Pt(size)
    run.font.name = "Calibri"
    run.font.color.rgb = color
    run.bold = bold
    run.italic = italic
    return p

def add_heading_styled(doc, text, level=1):
    """Agrega un título con estilo personalizado."""
    text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
    text = text.replace('**', '').replace('*', '')
    h = doc.add_heading(text, level=level)
    color_map = {1: AZUL_OSCURO, 2: AZUL_CLARO, 3: AZUL_OSCURO}
    size_map = {1: 16, 2: 13, 3: 11}
    for run in h.runs:
        run.font.color.rgb = color_map.get(level, AZUL_OSCURO)
        run.font.size = Pt(size_map.get(level, 11))
        run.font.name = "Calibri"
    return h

def add_diagram(doc, img_file):
    """Inserta un diagrama como imagen centrada con pie de figura."""
    img_path = os.path.join(DIAG_DIR, img_file)
    if not os.path.exists(img_path):
        add_paragraph_clean(doc, f"[Diagrama no disponible: {img_file}]", size=9, color=GRIS_CLARO, align=WD_ALIGN_PARAGRAPH.CENTER)
        return

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run()
    run.add_picture(img_path, width=Cm(15))

    doc.add_paragraph().paragraph_format.space_after = Pt(6)


# ─── CARÁTULA ────────────────────────────────────────────────────────────────

def build_cover(doc):
    """Construye la carátula profesional del documento."""
    # Fondo azul oscuro para la portada - lo hacemos con una tabla de una celda
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = t.rows[0].cells[0]
    set_cell_shading(cell, "1F5C99")

    # Configurar altura de celda
    tr = t.rows[0]._tr
    trPr = tr.get_or_add_trPr()
    trHeight = OxmlElement("w:trHeight")
    trHeight.set(qn("w:val"), "12000")  # altura en puntos (aprox 15cm)
    trHeight.set(qn("w:hRule"), "atLeast")
    trPr.append(trHeight)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Espacio superior
    p.add_run("\n\n")

    # Logo UNAJ
    if os.path.exists(IMG_UNAJ):
        run = p.add_run()
        run.add_picture(IMG_UNAJ, width=Cm(4))

    p.add_run("\n\n")

    # Títulos institucionales
    def add_cover_line(text, size=12, bold=False, italic=False):
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.font.name = "Calibri"
        r.font.color.rgb = BLANCO
        r.bold = bold
        r.italic = italic
        p.add_run("\n")

    add_cover_line("UNIVERSIDAD NACIONAL DE JULIACA", 14, True)
    add_cover_line("FACULTAD CIENCIAS DE LA INGENIERÍA", 12, True)
    add_cover_line("ESCUELA PROFESIONAL DE INGENIERÍA DE SOFTWARE Y SISTEMAS", 11, True)
    p.add_run("\n\n\n")

    add_cover_line('"Año de la recuperación del sector productivo y del fortalecimiento de la democracia"', 10, italic=True)
    p.add_run("\n\n")

    add_cover_line("ENTREGABLE 3", 18, True)
    add_cover_line("DOCUMENTACIÓN TÉCNICA DEL MÓDULO DE GESTIÓN", 13)
    add_cover_line("FINANCIERA Y CONTABLE – SISTEMA ERP", 13)
    p.add_run("\n")

    add_cover_line("APLICACIÓN DE INGENIERÍA DE SOFTWARE EN EL DESARROLLO", 11)
    add_cover_line("DE UN SISTEMA ERP MODULAR BAJO LA METODOLOGÍA SCRUM", 11)
    add_cover_line("PARA EL CURSO DE TALLER DE PROCESOS ERP", 11)
    p.add_run("\n\n\n")

    add_cover_line("Curso: Taller de Procesos ERP / ERP Process Workshop", 11)
    add_cover_line("Ciclo académico: 2026-I", 11)
    add_cover_line("Docente: M.Sc. Juan Carlos Pinto Larico", 11)

    p.add_run("\n\n")
    add_cover_line("Equipo Sprint:", 11, bold=True)
    add_cover_line("Alvis Danival Quispe Huayta – Sprint / Analista de Requisitos", 10)
    add_cover_line("Elias Ronald Ticona Callata – Backend Developer", 10)
    add_cover_line("Luis Fernando Cutiri Vilca – Frontend Developer", 10)
    add_cover_line("Edison David Supo Cruz – Arquitecto y Admin. Base de Datos", 10)

    p.add_run("\n\n\n")
    add_cover_line("Juliaca – Perú", 11)
    add_cover_line("Mayo, 2026", 11)

    doc.add_page_break()


# ─── CUERPO DEL DOCUMENTO ────────────────────────────────────────────────────

def build_content(doc):
    """Construye todo el contenido del documento a partir del markdown fuente."""

    md_path = os.path.join(BASE, "output", "ENTREGABLE_1_REVISADO.md")
    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Procesar línea por línea
    i = 0
    inserted_diagrams = set()
    in_code_block = False
    in_table_block = False
    table_lines_buffer = []
    bullet_list_buffer = []
    ordered_list_buffer = []

    def flush_bullet_list():
        nonlocal bullet_list_buffer
        if bullet_list_buffer:
            for item in bullet_list_buffer:
                p = doc.add_paragraph(style="List Bullet")
                text = re.sub(r'\*\*([^*]+)\*\*', r'\1', item)
                text = re.sub(r'`([^`]+)`', r'\1', text)
                text = text.replace('**', '').replace('*', '').replace('`', '')
                run = p.add_run(text.strip())
                run.font.size = Pt(11)
                run.font.name = "Calibri"
                run.font.color.rgb = GRIS_TEXTO
            bullet_list_buffer = []

    def flush_ordered_list():
        nonlocal ordered_list_buffer
        if ordered_list_buffer:
            for idx, item in enumerate(ordered_list_buffer, 1):
                p = doc.add_paragraph()
                text = re.sub(r'\*\*([^*]+)\*\*', r'\1', item)
                text = re.sub(r'`([^`]+)`', r'\1', text)
                text = text.replace('**', '').replace('*', '').replace('`', '')
                p.paragraph_format.left_indent = Cm(1.0)
                p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.space_after = Pt(1)
                run = p.add_run(f"{idx}. {text.strip()}")
                run.font.size = Pt(11)
                run.font.name = "Calibri"
                run.font.color.rgb = GRIS_TEXTO
            ordered_list_buffer = []

    def flush_table():
        nonlocal table_lines_buffer
        if len(table_lines_buffer) >= 2:
            headers = [h.strip() for h in table_lines_buffer[0].split("|")[1:-1]]
            rows = []
            for tl in table_lines_buffer[1:]:
                cells = [c.strip() for c in tl.split("|")[1:-1]]
                if cells:
                    rows.append(cells)
            if headers and rows:
                add_styled_table(doc, headers, rows)
        table_lines_buffer = []

    while i < len(lines):
        raw_line = lines[i]
        line = raw_line.rstrip("\n")

        # ── Detectar si la línea activa un diagrama ──
        matched_diagram = None
        for pattern, img_file in DIAGRAM_MAP:
            if img_file in inserted_diagrams:
                continue
            if re.search(pattern, line, re.IGNORECASE):
                matched_diagram = img_file
                break

        # ── Saltear bloques de código ──
        if line.startswith("```"):
            in_code_block = not in_code_block
            i += 1
            continue
        if in_code_block:
            i += 1
            continue

        # ── Saltear bloques de fórmula $$ ──
        if line.startswith("$$"):
            i += 1
            continue

        # ── Saltear separadores --- ──
        if line.strip() == "---":
            i += 1
            continue

        # ── LÍNEAS DE TIPO ────────────────────────────────────────────────

        # HEADING nivel 1 (## )
        if line.startswith("# ") and not line.startswith("## "):
            flush_bullet_list()
            flush_ordered_list()
            flush_table()
            add_heading_styled(doc, line[2:], level=1)

        # HEADING nivel 2
        elif line.startswith("## ") and not line.startswith("### "):
            flush_bullet_list()
            flush_ordered_list()
            flush_table()
            add_heading_styled(doc, line[3:], level=2)

        # HEADING nivel 3
        elif line.startswith("### ") and not line.startswith("#### "):
            flush_bullet_list()
            flush_ordered_list()
            flush_table()
            add_heading_styled(doc, line[4:], level=3)

        # HEADING nivel 4
        elif line.startswith("#### "):
            flush_bullet_list()
            flush_ordered_list()
            flush_table()
            add_heading_styled(doc, line[5:], level=4)

        # TABLA (| ... |)
        elif line.startswith("|"):
            if line.startswith("|---"):
                i += 1
                continue  # saltar línea separadora
            table_lines_buffer.append(line)
            in_table_block = True

        # BULLET LIST
        elif line.startswith("- "):
            flush_ordered_list()
            flush_table()
            bullet_list_buffer.append(line[2:])

        # LISTA NUMERADA (1. , 2. , etc.)
        elif re.match(r'^\d+\.\s', line):
            flush_bullet_list()
            flush_table()
            ordered_list_buffer.append(re.sub(r'^\d+\.\s', '', line))

        # BLOCKQUOTE (> ...)
        elif line.startswith("> "):
            flush_bullet_list()
            flush_ordered_list()
            flush_table()
            text = line[2:]
            text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
            text = text.replace('**', '').replace('*', '').replace('`', '')
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1.0)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(f"{text}")
            run.italic = True
            run.font.size = Pt(10)
            run.font.name = "Calibri"
            run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

        # INDENTED / código en línea
        elif line.startswith("    ") and len(line.strip()) > 0:
            flush_bullet_list()
            flush_ordered_list()
            flush_table()
            text = line.strip()
            text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
            text = text.replace('**', '').replace('*', '').replace('`', '')
            if text:
                add_paragraph_clean(doc, text, size=10, color=GRIS_TEXTO)

        # Párrafo normal
        elif len(line.strip()) > 0:
            flush_bullet_list()
            flush_ordered_list()
            flush_table()
            text = line.strip()
            # Limpiar marcas
            text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
            text = re.sub(r'`([^`]+)`', r'\1', text)
            text = text.replace('**', '').replace('*', '').replace('`', '')
            text = re.sub(r'\$\$[^$]+\$\$', '', text)
            if text:
                add_paragraph_clean(doc, text)

        # ── Insertar diagrama si corresponde ──
        if matched_diagram:
            flush_bullet_list()
            flush_ordered_list()
            flush_table()
            add_diagram(doc, matched_diagram)
            inserted_diagrams.add(matched_diagram)
            doc.add_page_break()

        i += 1

    # flush final
    flush_bullet_list()
    flush_ordered_list()
    flush_table()


# ─── PIE DE PÁGINA / NUMERACIÓN ──────────────────────────────────────────────

def add_footer(doc):
    """Agrega pie de página con numeración automática."""
    section = doc.sections[0]
    footer = section.footer
    footer.is_linked_to_previous = False
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Número de página automático
    run = p.add_run()
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    run._r.append(fldChar1)

    run2 = p.add_run()
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = " PAGE "
    run2._r.append(instrText)

    run3 = p.add_run()
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "end")
    run3._r.append(fldChar2)

    for r in p.runs:
        r.font.size = Pt(9)
        r.font.name = "Calibri"
        r.font.color.rgb = GRIS_CLARO


# ─── MAIN ────────────────────────────────────────────────────────────────────

def main():
    print("=== GENERANDO ENTREGABLE 3 FINAL (DOCX) ===")
    print(f"Diagramas encontrados: {len(os.listdir(DIAG_DIR))} archivos")

    doc = Document()

    # ── Configurar página ──
    section = doc.sections[0]
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.54)
    section.page_width = Cm(21.59)   # Carta
    section.page_height = Cm(27.94)

    # ── Carátula ──
    build_cover(doc)

    # ── Contenido ──
    build_content(doc)

    # ── Pie de página ──
    add_footer(doc)

    # ── Guardar ──
    doc.save(DOCX_OUT)
    print(f"[OK] Documento generado exitosamente: {DOCX_OUT}")

    # Verificar
    size_mb = os.path.getsize(DOCX_OUT) / (1024 * 1024)
    print(f"Tamaño del archivo: {size_mb:.2f} MB")


if __name__ == "__main__":
    main()