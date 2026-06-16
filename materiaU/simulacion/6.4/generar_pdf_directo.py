#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para generar PDF directamente usando reportlab
Ejemplo 6.4 - Tienda de Computadoras con Turnos
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib import colors

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_UNAJ = os.path.join(BASE_DIR, "UNAJ.png")
LOGO_CARRERA = os.path.join(BASE_DIR, "EPISS.png")
OUTPUT_PDF = os.path.join(BASE_DIR, "Guia_Ejemplo_6_4_ProModel.pdf")
IMG_DIR = os.path.join(BASE_DIR, "imagenes_extraidas")

def crear_pdf():
    """Crea el PDF con reportlab"""
    
    # Crear documento
    doc = SimpleDocTemplate(
        OUTPUT_PDF,
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18,
    )
    
    # Contenedor para los elementos
    story = []
    
    # Estilos
    styles = getSampleStyleSheet()
    
    # Estilo personalizado para título
    style_title = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#000000'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    style_subtitle = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#000000'),
        spaceAfter=20,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    style_heading2 = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#1f4788'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    style_heading3 = ParagraphStyle(
        'CustomHeading3',
        parent=styles['Heading3'],
        fontSize=12,
        textColor=colors.HexColor('#1f4788'),
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )
    
    style_normal = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=12,
        alignment=TA_JUSTIFY,
        fontName='Helvetica'
    )
    
    style_center = ParagraphStyle(
        'CustomCenter',
        parent=styles['Normal'],
        fontSize=10,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    # PORTADA
    # Logo UNAJ
    if os.path.exists(LOGO_UNAJ):
        img = Image(LOGO_UNAJ, width=2.5*inch, height=2.5*inch*0.314)
        story.append(img)
    
    story.append(Spacer(1, 0.2*inch))
    
    # Título universidad
    story.append(Paragraph("UNIVERSIDAD NACIONAL DE JULIACA", style_subtitle))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Logo carrera
    if os.path.exists(LOGO_CARRERA):
        img = Image(LOGO_CARRERA, width=2.0*inch, height=2.0*inch*0.314)
        story.append(img)
    
    story.append(Spacer(1, 0.2*inch))
    
    # Carrera
    story.append(Paragraph("ESCUELA PROFESIONAL DE INGENIERÍA DE SOFTWARE Y SISTEMAS", style_center))
    
    story.append(Spacer(1, 0.5*inch))
    
    # Título del trabajo
    story.append(Paragraph("GUÍA PRÁCTICA", style_title))
    story.append(Paragraph("EJEMPLO 6.4: SIMULACIÓN DE TIENDA DE COMPUTADORAS<br/>CON UTILIZACIÓN DE TURNOS EN PROMODEL", style_subtitle))
    
    story.append(Spacer(1, 0.5*inch))
    
    # Información del curso
    story.append(Paragraph("<b>CURSO: SIMULACIÓN DE SISTEMAS</b>", style_center))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph("DOCENTE: McS. SAMUEL QUISPE MAMANI", style_center))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph("ESTUDIANTE: ELIAS RONALD TICONA CALLATA", style_center))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph("8VO SEMESTRE - CICLO 2026-I", style_center))
    
    story.append(Spacer(1, 0.8*inch))
    
    # Fecha
    story.append(Paragraph("JULIACA - PERÚ<br/>2026", style_center))
    
    # Salto de página
    story.append(PageBreak())
    
    # CONTENIDO
    story.append(Paragraph("EJEMPLO 6.4: TIENDA DE COMPUTADORAS CON TURNOS DE TRABAJO", style_title))
    
    # 1. DESCRIPCIÓN DEL PROBLEMA
    story.append(Paragraph("1. DESCRIPCIÓN DEL PROBLEMA", style_heading2))
    
    story.append(Paragraph(
        "Los clientes compran computadoras en cierta tienda. Hay tres tipos de clientes:",
        style_normal
    ))
    
    story.append(Paragraph("• 40% compra computadoras económicas", style_normal))
    story.append(Paragraph("• 50% compra computadoras estándar", style_normal))
    story.append(Paragraph("• 10% compra computadoras de última generación", style_normal))
    
    story.append(Paragraph("<b>Parámetros del sistema:</b>", style_normal))
    story.append(Paragraph("• Tiempo entre arribos: Exponencial con media de 16 minutos", style_normal))
    story.append(Paragraph("• Tiempo de compra económica: Uniforme entre 8 y 12 minutos", style_normal))
    story.append(Paragraph("• Tiempo de compra estándar: Uniforme entre 10 y 16 minutos", style_normal))
    story.append(Paragraph("• Tiempo de compra última generación: Uniforme entre 14 y 22 minutos", style_normal))
    story.append(Paragraph("• La tienda tiene un solo dependiente", style_normal))
    
    story.append(Paragraph("<b>Horario de atención:</b>", style_normal))
    story.append(Paragraph("• Lunes a viernes: 9:00 a 13:00 h y 15:00 a 20:00 h", style_normal))
    story.append(Paragraph("• Sábado: 9:00 a 14:00 h", style_normal))
    story.append(Paragraph("• Domingo: Cerrado", style_normal))
    
    story.append(Paragraph(
        "<b>Objetivo:</b> Simular el modelo durante un mes para encontrar el tiempo promedio de espera antes de ser atendido.",
        style_normal
    ))
    
    # 2. PROCEDIMIENTO PASO A PASO
    story.append(PageBreak())
    story.append(Paragraph("2. PROCEDIMIENTO PASO A PASO", style_heading2))
    
    # PASO 1
    story.append(Paragraph("PASO 1: Definir las Localizaciones", style_heading3))
    story.append(Paragraph("1. Abra ProModel y cree un nuevo modelo.", style_normal))
    story.append(Paragraph("2. Vaya al menú <b>Build → Locations</b>", style_normal))
    story.append(Paragraph("3. Defina las siguientes localizaciones:", style_normal))
    
    # Tabla de localizaciones
    data = [
        ['Nombre', 'Capacidad', 'Unidades'],
        ['Puerta', '1', '1'],
        ['Espera', 'Infinite', '1'],
        ['Venta', '1', '1']
    ]
    
    t = Table(data, colWidths=[2*inch, 2*inch, 1.5*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(t)
    story.append(Spacer(1, 0.2*inch))
    
    # PASO 2
    story.append(Paragraph("PASO 2: Definir las Entidades", style_heading3))
    story.append(Paragraph("1. Vaya al menú <b>Build → Entities</b>", style_normal))
    story.append(Paragraph("2. Defina las siguientes entidades:", style_normal))
    
    data = [
        ['Nombre', 'Velocidad (fpm)'],
        ['Clientes', '150'],
        ['Pobres', '150'],
        ['Ricos', '150'],
        ['Magnates', '150']
    ]
    
    t = Table(data, colWidths=[2.5*inch, 2.5*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(t)
    story.append(Spacer(1, 0.2*inch))
    
    # PASO 3
    story.append(Paragraph("PASO 3: Programar las Llegadas", style_heading3))
    story.append(Paragraph("1. Vaya al menú <b>Build → Arrivals</b>", style_normal))
    story.append(Paragraph("2. Configure la llegada de clientes:", style_normal))
    
    data = [
        ['Entity', 'Location', 'Qty each', 'First Time', 'Frequency'],
        ['Clientes', 'Puerta', '1', '0', 'E(16) min']
    ]
    
    t = Table(data, colWidths=[1.2*inch, 1.2*inch, 1.2*inch, 1.2*inch, 1.2*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(t)
    story.append(Spacer(1, 0.2*inch))
    
    # Agregar imagen 1
    img1 = os.path.join(IMG_DIR, "captura_1.png")
    if os.path.exists(img1):
        story.append(Spacer(1, 0.2*inch))
        img = Image(img1, width=5.5*inch, height=5.5*inch*0.6)
        story.append(img)
        story.append(Paragraph('<i>Figura 1: Configuración de arribos de clientes</i>', style_center))
        story.append(Spacer(1, 0.2*inch))
    
    # PASO 4
    story.append(PageBreak())
    story.append(Paragraph("PASO 4: Configurar el Procesamiento y Ruteo", style_heading3))
    story.append(Paragraph("1. Vaya al menú <b>Build → Processing</b>", style_normal))
    story.append(Paragraph("2. Los clientes se dividen en tres tipos según probabilidades:", style_normal))
    story.append(Paragraph("• 40% se convierten en 'Pobres' (computadoras económicas)", style_normal))
    story.append(Paragraph("• 50% se convierten en 'Ricos' (computadoras estándar)", style_normal))
    story.append(Paragraph("• 10% se convierten en 'Magnates' (computadoras de última generación)", style_normal))
    
    story.append(Paragraph("3. Todos pasan a 'Espera' y luego a 'Venta' donde son atendidos:", style_normal))
    story.append(Paragraph("• Pobres: WAIT U(8,2) min", style_normal))
    story.append(Paragraph("• Ricos: WAIT U(10,3) min", style_normal))
    story.append(Paragraph("• Magnates: WAIT U(14,4) min", style_normal))
    
    # Agregar imagen 2
    img2 = os.path.join(IMG_DIR, "captura_2.png")
    if os.path.exists(img2):
        story.append(Spacer(1, 0.2*inch))
        img = Image(img2, width=5.5*inch, height=5.5*inch*0.6)
        story.append(img)
        story.append(Paragraph('<i>Figura 2: Lógica de la ruta de los clientes</i>', style_center))
        story.append(Spacer(1, 0.2*inch))
    
    # Agregar imagen 3
    img3 = os.path.join(IMG_DIR, "captura_3.png")
    if os.path.exists(img3):
        story.append(Spacer(1, 0.2*inch))
        img = Image(img3, width=5.0*inch, height=5.0*inch*0.6)
        story.append(img)
        story.append(Paragraph('<i>Figura 3: Esquematización del modelo</i>', style_center))
        story.append(Spacer(1, 0.2*inch))
    
    # PASO 5 - TURNOS
    story.append(PageBreak())
    story.append(Paragraph("PASO 5: Definir el Horario de Trabajo (Turnos)", style_heading3))
    
    story.append(Paragraph(
        "<b>Este es el paso más importante del ejercicio.</b> ProModel permite programar turnos de trabajo y descansos.",
        style_normal
    ))
    
    story.append(Paragraph("1. Active el editor de turnos: <b>Build → Shifts → Define</b>", style_normal))
    story.append(Paragraph("2. Se abrirá un calendario semanal.", style_normal))
    
    # Agregar imagen 4
    img4 = os.path.join(IMG_DIR, "captura_4.png")
    if os.path.exists(img4):
        story.append(Spacer(1, 0.2*inch))
        img = Image(img4, width=5.5*inch, height=5.5*inch*0.6)
        story.append(img)
        story.append(Paragraph('<i>Figura 4: Editor de turnos</i>', style_center))
        story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("3. Verifique que el icono con la taza de café permanezca <b>resaltado (desactivado)</b>", style_normal))
    story.append(Paragraph("4. Seleccione un día y deslice el ratón. El área se cubrirá de azul (horario de trabajo).", style_normal))
    story.append(Paragraph("5. Oprima la taza de café para <b>activar descansos</b>", style_normal))
    story.append(Paragraph("6. Deslice el ratón cubriendo horarios sin trabajo. Se superpondrá área roja (descansos).", style_normal))
    story.append(Paragraph("<b>Importante:</b> El área roja siempre debe quedar arriba del área azul.", style_normal))
    
    # Agregar imagen 5
    img5 = os.path.join(IMG_DIR, "captura_5.png")
    if os.path.exists(img5):
        story.append(Spacer(1, 0.2*inch))
        img = Image(img5, width=5.5*inch, height=5.5*inch*0.6)
        story.append(img)
        story.append(Paragraph('<i>Figura 5: Horario de descansos del lunes</i>', style_center))
        story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("7. Repita para todos los días:", style_normal))
    story.append(Paragraph("• Lunes a viernes: 9:00-13:00 y 15:00-20:00", style_normal))
    story.append(Paragraph("• Sábado: 9:00-14:00", style_normal))
    story.append(Paragraph("• Domingo: Cerrado", style_normal))
    
    # Agregar imagen 6
    img6 = os.path.join(IMG_DIR, "captura_6.png")
    if os.path.exists(img6):
        story.append(Spacer(1, 0.2*inch))
        img = Image(img6, width=5.5*inch, height=5.5*inch*0.6)
        story.append(img)
        story.append(Paragraph('<i>Figura 6: Programación completa de los turnos</i>', style_center))
        story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("8. Guarde el archivo: <b>File → Save As</b> con extensión .SFT", style_normal))
    
    # PASO 6
    story.append(PageBreak())
    story.append(Paragraph("PASO 6: Asignar Turnos a las Localizaciones", style_heading3))
    
    story.append(Paragraph("1. Active: <b>Build → Shifts → Assign</b>", style_normal))
    story.append(Paragraph("2. En <b>Locations</b> seleccione <b>Puerta</b> y <b>Venta</b>", style_normal))
    story.append(Paragraph("3. En <b>Shift Files</b> busque el archivo .SFT", style_normal))
    story.append(Paragraph("<b>Nota:</b> 'Espera' NO debe tener turnos asignados.", style_normal))
    
    # Agregar imagen 7
    img7 = os.path.join(IMG_DIR, "captura_7.png")
    if os.path.exists(img7):
        story.append(Spacer(1, 0.2*inch))
        img = Image(img7, width=5.5*inch, height=5.5*inch*0.6)
        story.append(img)
        story.append(Paragraph('<i>Figura 7: Asignación de turnos a las localizaciones</i>', style_center))
        story.append(Spacer(1, 0.2*inch))
    
    # PASO 7
    story.append(Paragraph("PASO 7: Configurar Opciones de Simulación", style_heading3))
    story.append(Paragraph("1. Vaya a <b>Simulation → Options</b>", style_normal))
    story.append(Paragraph("2. En <b>Run Length</b> seleccione <b>Calendar Date</b>", style_normal))
    story.append(Paragraph("3. Defina fechas de inicio y fin (30 días)", style_normal))
    
    # PASO 8
    story.append(Paragraph("PASO 8: Ejecutar la Simulación", style_heading3))
    story.append(Paragraph("1. Guarde el modelo", style_normal))
    story.append(Paragraph("2. Vaya a <b>Simulation → Run</b> o presione F10", style_normal))
    story.append(Paragraph("3. Observe la animación", style_normal))
    story.append(Paragraph("4. Al finalizar aparecerá <b>Failed Arrivals</b> (es normal)", style_normal))
    
    # PASO 9
    story.append(Paragraph("PASO 9: Analizar Resultados", style_heading3))
    story.append(Paragraph("<b>Tiempo promedio de espera por tipo de cliente:</b>", style_normal))
    story.append(Paragraph("• Pobres (computadoras económicas)", style_normal))
    story.append(Paragraph("• Ricos (computadoras estándar)", style_normal))
    story.append(Paragraph("• Magnates (computadoras de última generación)", style_normal))
    
    story.append(Paragraph("<b>Otros indicadores:</b>", style_normal))
    story.append(Paragraph("• % Utilización del dependiente", style_normal))
    story.append(Paragraph("• Número de clientes atendidos", style_normal))
    story.append(Paragraph("• Clientes rechazados (Failed Arrivals)", style_normal))
    
    # Conclusiones
    story.append(PageBreak())
    story.append(Paragraph("3. CONCLUSIONES", style_heading2))
    
    story.append(Paragraph(
        "1. La utilización de turnos en ProModel permite simular horarios de trabajo reales.",
        style_normal
    ))
    
    story.append(Paragraph(
        "2. El editor de turnos ofrece una interfaz visual intuitiva.",
        style_normal
    ))
    
    story.append(Paragraph(
        "3. Los 'Failed Arrivals' son normales cuando se simulan horarios de atención.",
        style_normal
    ))
    
    story.append(Paragraph(
        "4. La simulación con fechas calendario permite analizar períodos específicos.",
        style_normal
    ))
    
    story.append(Paragraph(
        "5. El análisis por tipo de cliente permite identificar segmentos desatendidos.",
        style_normal
    ))
    
    story.append(Paragraph(
        "6. Útil para evaluar necesidad de más personal o ajustar horarios.",
        style_normal
    ))
    
    # Referencias
    story.append(Paragraph("4. REFERENCIAS", style_heading2))
    
    story.append(Paragraph(
        "<i>ProModel Corporation. (2023).</i> ProModel User Guide. ProModel Corporation.",
        style_normal
    ))
    
    story.append(Paragraph(
        "<i>Harrell, C., Ghosh, B. K., & Bowden, R. (2012).</i> Simulation Using ProModel (3rd ed.). McGraw-Hill.",
        style_normal
    ))
    
    # Construir PDF
    doc.build(story)
    
    print(f"✓ PDF generado exitosamente!")
    print(f"  Archivo: {OUTPUT_PDF}")

def main():
    """Función principal"""
    try:
        print("Generando PDF con reportlab...")
        crear_pdf()
    except ImportError:
        print("ERROR: No se encuentra la librería reportlab")
        print("Instale con: pip install reportlab")
    except Exception as e:
        print(f"ERROR al generar PDF: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
