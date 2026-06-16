#!/usr/bin/env python3
"""
Convierte ENTREGABLE_1_REVISADO.md → DOCX + PDF
Insertando los 25 diagramas UML en sus secciones correspondientes.
"""
import os, base64, re
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = "/home/elias/unaj/calidad/apaquarto/materiaU/ERP"
MD_PATH = os.path.join(BASE, "output", "ENTREGABLE_1_REVISADO.md")
DIAG_DIR = os.path.join(BASE, "output", "diagramas")
OUT_DIR = os.path.join(BASE, "output")
DOCX_OUT = os.path.join(OUT_DIR, "ENTREGABLE_1_FINAL.docx")
PDF_OUT = os.path.join(OUT_DIR, "ENTREGABLE_1_FINAL.pdf")

# Mapeo de palabras clave en el texto → archivos de diagrama
DIAGRAM_MAP = [
    # Generales
    (r"8\.1\.1 Diagrama de Casos de Uso.*?Sprint / Analista", "alvis_1_casos_uso.png"),
    (r"8\.1\.2 Diagrama de Clases.*?Artefactos del Sprint", "alvis_2_clases.png"),
    (r"8\.1\.3 Diagrama de Secuencia.*?Levantamiento de Requisitos", "alvis_3_secuencia.png"),
    (r"8\.1\.4 Diagrama de Objetos.*?Sprint 0", "alvis_4_objetos.png"),
    (r"8\.1\.5 Diagrama de Actividad.*?Sprint 0", "alvis_5_actividad.png"),
    # Elias
    (r"8\.2\.1 Diagrama de Casos de Uso.*?Backend", "elias_1_casos_uso.png"),
    (r"8\.2\.2 Diagrama de Clases.*?Backend", "elias_2_clases.png"),
    (r"8\.2\.3 Diagrama de Secuencia.*?Autenticación JWT", "elias_3_secuencia.png"),
    (r"8\.2\.4 Diagrama de Objetos.*?Backend", "elias_4_objetos.png"),
    (r"8\.2\.5 Diagrama de Componentes.*?Backend", "elias_5_componentes.png"),
    # Luis
    (r"8\.3\.1 Diagrama de Casos de Uso.*?Interfaz de Usuario", "luis_1_casos_uso.png"),
    (r"8\.3\.2 Diagrama de Clases.*?MVVM", "luis_2_clases.png"),
    (r"8\.3\.3 Diagrama de Secuencia.*?Flujo de Pantallas", "luis_3_secuencia.png"),
    (r"8\.3\.4 Diagrama de Objetos.*?WPF", "luis_4_objetos.png"),
    (r"8\.3\.5 Diagrama de Estados.*?Navegación", "luis_5_estados.png"),
    # Edison
    (r"8\.4\.1 Diagrama de Casos de Uso.*?Base de Datos", "edison_1_casos_uso.png"),
    (r"8\.4\.2 Diagrama de Clases.*?Esquema de Base de Datos", "edison_2_clases.png"),
    (r"8\.4\.3 Diagrama de Secuencia.*?Migración", "edison_3_secuencia.png"),
    (r"8\.4\.4 Diagrama de Objetos.*?Base de Datos", "edison_4_objetos.png"),
    (r"8\.4\.5 Normalización de Base de Datos", "edison_5_normalizacion.png"),
    # Generales (al final del documento, en la sección de diagramas)
    (r"Diagrama de Casos de Uso.*?Módulo ERP", "1_casos_uso.png"),
    (r"Diagrama de Clases.*?Módulo ERP", "2_clases.png"),
    (r"Diagrama de Secuencia.*?Cálculo de Planilla Mensual", "3_secuencia.png"),
    (r"Diagrama Entidad.*?Relaciones", "4_entidad_relaciones.png"),
    (r"Diagrama de Objetos.*?Módulo Gestión", "5_objetos.png"),
]

def add_image_to_doc(doc, img_path, width_cm=15):
    """Agrega una imagen centrada con pie de figura."""
    if not os.path.exists(img_path):
        doc.add_paragraph(f"[Diagrama no encontrado: {img_path}]")
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(img_path, width=Cm(width_cm))
    # Nombre del archivo como pie
    fname = os.path.basename(img_path).replace(".png", "").replace("_", " ").title()
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = cap.add_run(f"Figura: {fname}")
    r.italic = True
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x60, 0x60, 0x60)

def markdown_to_docx():
    """Lee el markdown, lo parsea básicamente y genera DOCX con imágenes."""
    doc = Document()
    
    # Configurar página
    section = doc.sections[0]
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.54)
    
    with open(MD_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Separar por líneas
    lines = content.split("\n")
    
    # Detectar qué diagramas ya insertamos para no duplicar
    inserted = set()
    
    i = 0
    while i < len(lines):
        line = lines[i]
        
        # Detectar si esta línea menciona un diagrama
        matched_diagram = None
        for pattern, img_file in DIAGRAM_MAP:
            if img_file in inserted:
                continue
            if re.search(pattern, line, re.IGNORECASE):
                matched_diagram = img_file
                break
        
        # Headings
        if line.startswith("# "):
            p = doc.add_heading(line[2:], level=1)
            for r in p.runs:
                r.font.color.rgb = RGBColor(0x1F, 0x5C, 0x99)
                r.font.size = Pt(14)
        elif line.startswith("## "):
            p = doc.add_heading(line[3:], level=2)
            for r in p.runs:
                r.font.color.rgb = RGBColor(0x2E, 0x74, 0xB5)
                r.font.size = Pt(12)
        elif line.startswith("### "):
            p = doc.add_heading(line[4:], level=3)
            for r in p.runs:
                r.font.color.rgb = RGBColor(0x1F, 0x5C, 0x99)
                r.font.size = Pt(11)
        elif line.startswith("| "):
            # Tabla - la manejamos por bloques
            table_lines = []
            while i < len(lines) and (lines[i].startswith("|") or lines[i].strip() == ""):
                if lines[i].startswith("|") and not lines[i].startswith("|---"):
                    table_lines.append(lines[i])
                i += 1
            i -= 1  # Ajustar
            
            if len(table_lines) >= 2:
                headers = [h.strip() for h in table_lines[0].split("|")[1:-1]]
                rows = []
                for tl in table_lines[1:]:
                    cells = [c.strip() for c in tl.split("|")[1:-1]]
                    if cells:
                        rows.append(cells)
                
                if headers and rows:
                    t = doc.add_table(rows=1, cols=len(headers))
                    t.style = "Table Grid"
                    for j, h in enumerate(headers):
                        cell = t.rows[0].cells[j]
                        cell.text = h
                        if cell.paragraphs[0].runs:
                            cell.paragraphs[0].runs[0].bold = True
                            cell.paragraphs[0].runs[0].font.size = Pt(9)
                    for row_data in rows:
                        rc = t.add_row().cells
                        for j, val in enumerate(row_data):
                            if j < len(rc):
                                rc[j].text = val
                                if rc[j].paragraphs[0].runs:
                                    rc[j].paragraphs[0].runs[0].font.size = Pt(8)
                    doc.add_paragraph()  # espacio
        elif line.startswith("- `") or line.startswith("- **"):
            # Bullet
            p = doc.add_paragraph(style="List Bullet")
            clean = line.lstrip("- ").lstrip("* ")
            r = p.add_run(clean)
            r.font.size = Pt(11)
        elif line.startswith("1. ") or line.startswith("2. ") or line.startswith("3. "):
            # Lista numerada
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1.0)
            r = p.add_run(line)
            r.font.size = Pt(11)
        elif line.startswith("    ") and len(line.strip()) > 0:
            # Sangría
            p = doc.add_paragraph(line.strip())
            p.paragraph_format.left_indent = Cm(1.5)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            for r in p.runs:
                r.font.size = Pt(11)
        elif line.startswith("> "):
            # Cita (historia de usuario)
            p = doc.add_paragraph(line[2:])
            p.paragraph_format.left_indent = Cm(1.0)
            for r in p.runs:
                r.italic = True
                r.font.size = Pt(10)
        elif line.startswith("$$") or line.startswith("```"):
            # Fórmula o código - omitir (no renderizable en docx simple)
            pass
        elif len(line.strip()) > 0 and not line.startswith("---") and not line.startswith("*"):
            # Párrafo normal
            p = doc.add_paragraph(line)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            for r in p.runs:
                r.font.size = Pt(11)
        
        # Insertar diagrama después de la línea que coincide
        if matched_diagram:
            img_path = os.path.join(DIAG_DIR, matched_diagram)
            add_image_to_doc(doc, img_path)
            inserted.add(matched_diagram)
            doc.add_page_break()
        
        i += 1
    
    doc.save(DOCX_OUT)
    print(f"[OK] DOCX generado: {DOCX_OUT}")
    return DOCX_OUT


def generate_pdf_from_html():
    """Genera PDF usando WeasyPrint con HTML que incluye diagramas base64."""
    from weasyprint import HTML as WP_HTML
    
    # Construir HTML embebiendo imágenes base64
    html_parts = [
        '<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8">',
        '<style>',
        'body {font-family:Calibri,Arial,sans-serif;font-size:11pt;color:#222;line-height:1.5;margin:2.54cm;}',
        'h1 {font-size:14pt;color:#1F5C99;margin:18px 0 8px;}',
        'h2 {font-size:12pt;color:#2E74B5;margin:14px 0 6px;}',
        'h3 {font-size:11pt;color:#1F5C99;margin:12px 0 6px;}',
        'p {text-align:justify;margin-bottom:8px;}',
        'table {width:100%;border-collapse:collapse;margin-bottom:12px;font-size:9pt;}',
        'th,td {border:1px solid #999;padding:4px 6px;vertical-align:top;}',
        'th {background:#D9E2F3;font-weight:bold;text-align:center;}',
        '.diagram {text-align:center;margin:16px 0;}',
        '.diagram img {max-width:100%;height:auto;}',
        '.diagram-caption {font-style:italic;font-size:9pt;color:#666;text-align:center;}',
        'pre {background:#f5f5f5;padding:8px;font-size:8pt;border:1px solid #ddd;overflow-x:auto;}',
        '.page-break {page-break-after:always;}',
        'blockquote {border-left:3px solid #ccc;padding-left:12px;margin-left:0;color:#555;}',
        '</style></head><body>'
    ]
    
    with open(MD_PATH, "r", encoding="utf-8") as f:
        md_content = f.read()
    
    # Procesar markdown a HTML básico usando while loop (como DOCX)
    lines = md_content.split("\n")
    inserted = set()
    
    i = 0
    while i < len(lines):
        line = lines[i]
        
        if line.startswith("# "):
            html_parts.append(f'<h1>{line[2:]}</h1>')
        elif line.startswith("## "):
            html_parts.append(f'<h2>{line[3:]}</h2>')
        elif line.startswith("### "):
            html_parts.append(f'<h3>{line[4:]}</h3>')
        elif line.startswith("| "):
            table_html = []
            while i < len(lines) and (lines[i].startswith("|") or lines[i].strip() == ""):
                if lines[i].startswith("|") and not lines[i].startswith("|---"):
                    cells = lines[i].split("|")[1:-1]
                    row_html = "<tr>" + "".join(f"<td>{c.strip()}</td>" for c in cells) + "</tr>"
                    table_html.append(row_html)
                i += 1
            i -= 1  # ajustar porque while incrementa de más
            
            if len(table_html) >= 2:
                header_html = table_html[0].replace("<td>", "<th>").replace("</td>", "</th>")
                body_html = "".join(table_html[1:])
                html_parts.append(f"<table>{header_html}{body_html}</table>")
        elif line.startswith("> "):
            html_parts.append(f'<blockquote><p>{line[2:]}</p></blockquote>')
        elif line.startswith("$$"):
            pass  # Skip formula
        elif line.startswith("```"):
            # Código - buscar bloque
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                code_lines.append(lines[i])
                i += 1
            if code_lines:
                html_parts.append(f'<pre>{"<br>".join(code_lines)}</pre>')
        elif line.startswith("- `") or line.startswith("- **") or line.startswith("- "):
            # Bullet list
            clean = line.lstrip("- ").lstrip("* ")
            html_parts.append(f'<ul><li>{clean}</li></ul>')
        elif line.startswith("1. ") or line.startswith("2. ") or line.startswith("3. "):
            # Numerada
            html_parts.append(f'<ol><li>{line[3:]}</li></ol>')
        elif len(line.strip()) > 0 and not line.startswith("---") and not line.startswith("*"):
            # Párrafo normal
            html_parts.append(f'<p>{line}</p>')
        
        # Insertar diagrama
        matched_diagram = None
        for pattern, img_file in DIAGRAM_MAP:
            if img_file in inserted:
                continue
            if re.search(pattern, line, re.IGNORECASE):
                matched_diagram = img_file
                break
        
        if matched_diagram:
            img_path = os.path.join(DIAG_DIR, matched_diagram)
            if os.path.exists(img_path):
                with open(img_path, "rb") as fimg:
                    b64 = base64.b64encode(fimg.read()).decode()
                fname = os.path.basename(img_path).replace(".png", "").replace("_", " ").title()
                html_parts.append(
                    f'<div class="diagram"><img src="data:image/png;base64,{b64}" />'
                    f'<div class="diagram-caption">Figura: {fname}</div></div><div class="page-break"></div>'
                )
                inserted.add(matched_diagram)
        
        i += 1
    
    html_parts.append("</body></html>")
    html_content = "\n".join(html_parts)
    
    html_path = os.path.join(OUT_DIR, "ENTREGABLE_1_FINAL.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    WP_HTML(filename=html_path).write_pdf(PDF_OUT)
    print(f"[OK] PDF generado: {PDF_OUT}")
    return PDF_OUT


if __name__ == "__main__":
    print("=== Generando ENTREGABLE_1_FINAL (DOCX + PDF con diagramas) ===")
    
    # 1. DOCX
    docx_path = markdown_to_docx()
    
    # 2. PDF con diagramas embebidos
    pdf_path = generate_pdf_from_html()
    
    print("\n=== COMPLETADO ===")
    print(f"DOCX: {docx_path}")
    print(f"PDF : {pdf_path}")