#!/usr/bin/env python3
"""
Script para generar PDF desde Markdown usando markdown y reportlab
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Preformatted
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import re

def markdown_to_pdf(input_file, output_file):
    """Convierte archivo Markdown a PDF"""
    
    # Crear documento PDF
    doc = SimpleDocTemplate(
        output_file,
        pagesize=A4,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18,
    )
    
    # Estilos
    styles = getSampleStyleSheet()
    
    # Estilo personalizado para títulos
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='#1a5490',
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor='#1a5490',
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor='#2c5aa0',
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )
    
    heading3_style = ParagraphStyle(
        'CustomHeading3',
        parent=styles['Heading3'],
        fontSize=12,
        textColor='#3d6bb3',
        spaceAfter=8,
        spaceBefore=8,
        fontName='Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=10,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
    )
    
    code_style = ParagraphStyle(
        'Code',
        parent=styles['Code'],
        fontSize=8,
        leftIndent=20,
        fontName='Courier',
        textColor='#333333',
        backColor='#f5f5f5',
        spaceAfter=10,
        spaceBefore=10,
    )
    
    # Leer archivo markdown
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Construir elementos del PDF
    story = []
    
    # Procesar línea por línea
    lines = content.split('\n')
    in_code_block = False
    code_block = []
    
    i = 0
    while i < len(lines):
        line = lines[i]
        
        # Detectar bloques de código
        if line.strip().startswith('```'):
            if in_code_block:
                # Fin del bloque de código
                code_text = '\n'.join(code_block)
                # Limpiar y formatear código
                code_text = code_text.replace('<', '<').replace('>', '>')
                pre = Preformatted(code_text, code_style)
                story.append(pre)
                story.append(Spacer(1, 0.2*inch))
                code_block = []
                in_code_block = False
            else:
                # Inicio del bloque de código
                in_code_block = True
            i += 1
            continue
        
        if in_code_block:
            code_block.append(line)
            i += 1
            continue
        
        # Saltar líneas vacías
        if not line.strip():
            if story and not isinstance(story[-1], Spacer):
                story.append(Spacer(1, 0.1*inch))
            i += 1
            continue
        
        # Detectar separadores
        if line.strip() == '---':
            story.append(Spacer(1, 0.3*inch))
            i += 1
            continue
        
        # Detectar títulos
        if line.startswith('# '):
            text = line[2:].strip()
            if i == 0 or 'Arquitectura' in text:
                story.append(Paragraph(text, title_style))
                story.append(Spacer(1, 0.3*inch))
            else:
                story.append(PageBreak())
                story.append(Paragraph(text, heading1_style))
                story.append(Spacer(1, 0.2*inch))
        elif line.startswith('## '):
            text = line[3:].strip()
            story.append(Paragraph(text, heading1_style))
            story.append(Spacer(1, 0.15*inch))
        elif line.startswith('### '):
            text = line[4:].strip()
            story.append(Paragraph(text, heading2_style))
            story.append(Spacer(1, 0.1*inch))
        elif line.startswith('#### '):
            text = line[5:].strip()
            story.append(Paragraph(text, heading3_style))
            story.append(Spacer(1, 0.1*inch))
        # Detectar listas
        elif line.strip().startswith('- ') or line.strip().startswith('* '):
            text = line.strip()[2:]
            # Limpiar markdown básico - usar regex para pares correctos
            text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'`(.+?)`', r'<font name="Courier">\1</font>', text)
            bullet = '•'
            story.append(Paragraph(f"{bullet} {text}", normal_style))
        # Detectar listas numeradas
        elif re.match(r'^\d+\.\s', line.strip()):
            text = re.sub(r'^\d+\.\s', '', line.strip())
            text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
            story.append(Paragraph(text, normal_style))
        # Texto normal
        else:
            text = line.strip()
            # Limpiar markdown básico - usar regex para pares correctos
            text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', text)
            text = re.sub(r'`(.+?)`', r'<font name="Courier" size="9">\1</font>', text)
            
            if text:
                story.append(Paragraph(text, normal_style))
        
        i += 1
    
    # Generar PDF
    doc.build(story)
    print(f"✓ PDF generado exitosamente: {output_file}")

if __name__ == "__main__":
    input_file = "arquitectura_plataforma_portugues.md"
    output_file = "arquitectura_plataforma_portugues.pdf"
    
    try:
        markdown_to_pdf(input_file, output_file)
    except Exception as e:
        print(f"Error al generar PDF: {e}")
        import traceback
        traceback.print_exc()
