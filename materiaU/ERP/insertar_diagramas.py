#!/usr/bin/env python3
"""
Inserta los 5 diagramas UML en el DOCX y regenera el PDF con imágenes incrustadas.
Crea archivos finales:  Entregable_1_FINAL.docx  y  Entregable_1_FINAL.pdf
"""
import os, base64
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE = "/home/elias/unaj/calidad/apaquarto/materiaU/ERP"
OUT  = os.path.join(BASE, "output")
DIG  = os.path.join(OUT,  "diagramas")

DIAG = {
    1: os.path.join(DIG, "1_casos_uso.png"),
    2: os.path.join(DIG, "2_clases.png"),
    3: os.path.join(DIG, "3_secuencia.png"),
    4: os.path.join(DIG, "4_entidad_relaciones.png"),
    5: os.path.join(DIG, "5_objetos.png"),
}

LABELS = {
    1: "Figura 1 – Diagrama de Casos de Uso",
    2: "Figura 2 – Diagrama de Clases",
    3: "Figura 3 – Diagrama de Secuencia (Cálculo de Planilla Mensual)",
    4: "Figura 4 – Diagrama Entidad-Relaciones",
    5: "Figura 5 – Diagrama de Objetos",
}

BLUE  = RGBColor(0x1F, 0x5C, 0x99)
LBLUE = RGBColor(0x2E, 0x74, 0xB5)

# ── helpers ──────────────────────────────────────────────────
def img_b64(n):
    p = DIAG[n]
    with open(p, "rb") as f:
        return base64.b64encode(f.read()).decode()

def add_img_docx(doc, n, width_in=6.0):
    """Agrega imagen centrada con pie de figura al doc"""
    doc.add_picture(DIAG[n], width=Inches(width_in))
    # Centrar la imagen
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    # Pie de figura
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(LABELS[n])
    r.italic = True; r.font.size = Pt(9)
    r.font.color.rgb = LBLUE
    doc.add_paragraph()   # espacio


# ── ACTUALIZAR DOCX ───────────────────────────────────────────
def update_docx():
    src = os.path.join(OUT, "Entregable_1_ERP_GestionFinanciera.docx")
    dst = os.path.join(OUT, "Entregable_1_FINAL.docx")

    doc = Document(src)

    # Buscamos los marcadores de las figuras en el documento
    # y los reemplazamos insertando la imagen inmediatamente después
    diag_map = {
        "Figura 1: Diagrama de Casos de Uso": 1,
        "Figura 2: Diagrama de Clases":       2,
        "Figura 3: Diagrama de Secuencia":    3,
        "Figura 3: Diagrama de Secuencia – elaborar en Visual Paradigm": 3,
        "Figura 4: Diagrama Entidad-Relaciones": 4,
        "Figura 5: Diagrama de Objetos":      5,
    }

    # Recolectamos índices a insertar DESPUÉS de cada párrafo marcador
    # (procesamos en orden inverso para no desplazar índices)
    targets = []
    for i, para in enumerate(doc.paragraphs):
        for key, num in diag_map.items():
            if key in para.text:
                targets.append((i, num))
                break

    # Eliminar duplicados (puede haber 2 "Figura 3" si el marcador se repite)
    seen = set()
    unique = []
    for idx, num in targets:
        if num not in seen:
            seen.add(num)
            unique.append((idx, num))

    # Insertar en orden INVERSO para no romper índices
    for para_idx, num in sorted(unique, reverse=True):
        para = doc.paragraphs[para_idx]
        # Insertamos la imagen + caption DESPUÉS del párrafo marcador
        # En python-docx no hay insert_after directo; usamos _element
        from docx.oxml.ns import qn
        from lxml import etree
        import copy

        # Crear un párrafo temporal vacío, dibujar imagen en él, extraer XML
        # Más sencillo: añadir al final y mover XML
        # ─ Hack: añadimos la imagen al final del doc y movemos el XML
        prev_len = len(doc.paragraphs)
        doc.add_picture(DIAG[num], width=Inches(5.8))
        img_para = doc.paragraphs[-1]
        img_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # Caption
        doc.add_paragraph()
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = cap.add_run(LABELS[num])
        r.italic = True; r.font.size = Pt(9)
        r.font.color.rgb = LBLUE
        doc.add_paragraph()

        # Recolectar los 4 nuevos elementos (img, cap, blank)
        new_elements = [p._p for p in doc.paragraphs[prev_len:]]

        # Moverlos después del párrafo marcador
        ref_element = para._p
        parent = ref_element.getparent()
        ref_idx = list(parent).index(ref_element)
        for j, el in enumerate(new_elements):
            parent.remove(el)
            parent.insert(ref_idx + 1 + j, el)

    doc.save(dst)
    print(f"[OK] DOCX final: {dst}")
    return dst


# ── REGENERAR PDF con imágenes ────────────────────────────────
def make_img_tag(n, max_w="700px"):
    b = img_b64(n)
    return (f'<figure style="text-align:center;margin:14px 0;">'
            f'<img src="data:image/png;base64,{b}" '
            f'style="width:100%;max-width:{max_w};border:1px solid #ddd;padding:4px;"/>'
            f'<figcaption style="font-style:italic;font-size:8pt;color:#666;margin-top:4px;">'
            f'{LABELS[n]}</figcaption></figure>')

def update_pdf():
    html_src = os.path.join(OUT, "Entregable_1_ERP_GestionFinanciera.html")
    html_dst = os.path.join(OUT, "Entregable_1_FINAL.html")
    pdf_dst  = os.path.join(OUT, "Entregable_1_FINAL.pdf")

    with open(html_src, "r", encoding="utf-8") as f:
        html = f.read()

    # Reemplazar los placeholders de figura con imágenes reales
    replacements = {
        '<p class="italic-note">Figura 1: Diagrama de Casos de Uso – elaborar en Visual Paradigm (https://online.visual-paradigm.com/)</p>':
            make_img_tag(1),
        '<p class="italic-note">Figura 2: Diagrama de Clases – elaborar en Visual Paradigm</p>':
            make_img_tag(2),
        '<p class="italic-note">Figura 3: Cálculo de Planilla Mensual</p>':
            f'<p class="italic-note">Figura 3: Cálculo de Planilla Mensual</p>',   # keepcaption, image below
        '<p class="italic-note">Figura 3: Diagrama de Secuencia – elaborar en Visual Paradigm</p>':
            make_img_tag(3),
        '<p class="italic-note">Figura 4: Diagrama Entidad-Relaciones – elaborar en Visual Paradigm</p>':
            make_img_tag(4),
        '<p class="italic-note">Figura 5: Diagrama de Objetos – elaborar en Visual Paradigm</p>':
            make_img_tag(5),
    }

    for old, new in replacements.items():
        html = html.replace(old, new)

    with open(html_dst, "w", encoding="utf-8") as f:
        f.write(html)

    from weasyprint import HTML as WP
    WP(filename=html_dst).write_pdf(pdf_dst)
    print(f"[OK] PDF final: {pdf_dst}")
    return pdf_dst


if __name__ == "__main__":
    print("=== Insertando diagramas en DOCX y PDF ===")
    update_docx()
    update_pdf()
    print("\n=== LISTO ===")
    print(f"DOCX: {OUT}/Entregable_1_FINAL.docx")
    print(f"PDF : {OUT}/Entregable_1_FINAL.pdf")
