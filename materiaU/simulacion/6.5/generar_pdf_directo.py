#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para generar PDF directamente usando reportlab
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib import colors

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_UNAJ = os.path.join(BASE_DIR, "..", "UNAJ.png")
LOGO_CARRERA = os.path.join(BASE_DIR, "..", "EPISS.png")
OUTPUT_PDF = os.path.join(BASE_DIR, "Guia_Ejemplo_6_5_ProModel.pdf")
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
        fontSize=11,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    # PORTADA
    # Logo UNAJ
    if os.path.exists(LOGO_UNAJ):
        img = Image(LOGO_UNAJ, width=2.5*inch, height=2.5*inch*0.314)  # Proporción aproximada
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
    story.append(Paragraph("EJEMPLO 6.5: SIMULACIÓN DE PROCESO DE TORNEADO<br/>CON REGLAS DE RUTEO EN PROMODEL", style_subtitle))
    
    story.append(Spacer(1, 0.5*inch))
    
    # Información del curso
    story.append(Paragraph("<b>CURSO: SIMULACIÓN DE SISTEMAS</b>", style_center))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph("DOCENTE: McS. SAMUEL QUISPE MAMANI", style_center))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph("ESTUDIANTE: ELIAS RONALD TICONA CALLATA", style_center))
    
    story.append(Spacer(1, 0.8*inch))
    
    # Fecha
    story.append(Paragraph("JULIACA - PERÚ<br/>2026", style_center))
    
    # Salto de página
    story.append(PageBreak())
    
    # CONTENIDO
    story.append(Paragraph("EJEMPLO 6.5: PROCESO DE MANUFACTURA CON REGLAS DE RUTEO", style_title))
    
    # 1. DESCRIPCIÓN DEL PROBLEMA
    story.append(Paragraph("1. DESCRIPCIÓN DEL PROBLEMA", style_heading2))
    
    story.append(Paragraph(
        "El proceso de manufactura consta de 2 tornos y un almacén donde las piezas "
        "esperan antes de ser procesadas. Los parámetros del sistema son:",
        style_normal
    ))
    
    story.append(Paragraph("• Torno 1: Tiempo de proceso = 12 min/pieza", style_normal))
    story.append(Paragraph("• Torno 2: Tiempo de proceso = 15 min/pieza", style_normal))
    story.append(Paragraph("• Tasa de entrada: 6 piezas/hora con distribución de Poisson", style_normal))
    story.append(Paragraph("• Almacén: Capacidad infinita", style_normal))
    
    story.append(Paragraph(
        "<b>Objetivo:</b> Simular el proceso de torneado utilizando reglas de ruteo en ProModel.",
        style_normal
    ))
    
    # 2. PROCEDIMIENTO PASO A PASO
    story.append(Paragraph("2. PROCEDIMIENTO PASO A PASO", style_heading2))
    
    # PASO 1
    story.append(Paragraph("PASO 1: Definir las Localizaciones", style_heading3))
    story.append(Paragraph("1. Abra ProModel y cree un nuevo modelo.", style_normal))
    story.append(Paragraph("2. Vaya al menú <b>Build → Locations</b>", style_normal))
    story.append(Paragraph("3. Defina las siguientes localizaciones con sus capacidades:", style_normal))
    
    # Tabla de localizaciones
    data = [
        ['Nombre', 'Capacidad', 'Unidades'],
        ['Almacén', 'Infinite', '1'],
        ['Torno_1', '1', '1'],
        ['Torno_2', '1', '1']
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
    
    story.append(Paragraph(
        '<b>Nota:</b> La capacidad "Infinite" permite que el almacén reciba cualquier cantidad de piezas.',
        style_normal
    ))
    
    # Agregar imagen 1
    img1 = os.path.join(IMG_DIR, "captura_1.png")
    if os.path.exists(img1):
        story.append(Spacer(1, 0.2*inch))
        img = Image(img1, width=5.5*inch, height=5.5*inch*0.6)  # Ajustar proporción
        story.append(img)
        story.append(Paragraph('<i>Figura 1: Ventana de definición de localizaciones en ProModel</i>', style_center))
        story.append(Spacer(1, 0.2*inch))
    
    # PASO 2
    story.append(Paragraph("PASO 2: Definir la Entidad", style_heading3))
    story.append(Paragraph("1. Vaya al menú <b>Build → Entities</b>", style_normal))
    story.append(Paragraph("2. Defina la entidad con los siguientes parámetros:", style_normal))
    
    data = [
        ['Nombre', 'Velocidad (fpm)'],
        ['Pieza', '150']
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
    story.append(Paragraph("2. Configure la llegada de piezas al almacén:", style_normal))
    
    data = [
        ['Entity', 'Location', 'Qty each', 'First Time', 'Frequency'],
        ['Pieza', 'Almacén', '1', '0', 'E(10) min']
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
    
    story.append(Paragraph(
        '<b>Explicación:</b> La función E(10) representa una distribución exponencial con media de 10 minutos, '
        'equivalente a 6 piezas/hora (distribución de Poisson).',
        style_normal
    ))
    
    # Salto de página
    story.append(PageBreak())
    
    # PASO 4
    story.append(Paragraph("PASO 4: Configurar el Procesamiento y Ruteo", style_heading3))
    story.append(Paragraph("1. Vaya al menú <b>Build → Processing</b>", style_normal))
    story.append(Paragraph("2. Configure el procesamiento desde el Almacén hacia los tornos:", style_normal))
    story.append(Paragraph("<b>En la sección Process:</b>", style_normal))
    
    data = [
        ['Entity', 'Location', 'Operation'],
        ['Pieza', 'Almacén', '(dejar vacío)']
    ]
    
    t = Table(data, colWidths=[2*inch, 2*inch, 2*inch])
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
    
    story.append(Paragraph("<b>En la sección Routing:</b>", style_normal))
    
    data = [
        ['Output', 'Destination', 'Rule', 'Move Logic'],
        ['Pieza', 'Torno_1', 'FIRST 1', 'MOVE FOR 1'],
        ['Pieza', 'Torno_2', 'FIRST 1', 'MOVE FOR 1']
    ]
    
    t = Table(data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch])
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
    
    story.append(Paragraph(
        '<b>Nota:</b> La regla FIRST indica que la pieza se moverá al primer torno disponible. '
        'Si ambos están disponibles, se elegirá Torno_1.',
        style_normal
    ))
    
    # Agregar imagen 2
    img2 = os.path.join(IMG_DIR, "captura_2.png")
    if os.path.exists(img2):
        story.append(Spacer(1, 0.2*inch))
        img = Image(img2, width=5.5*inch, height=5.5*inch*0.6)
        story.append(img)
        story.append(Paragraph('<i>Figura 2: Configuración de procesamiento y ruteo en ProModel</i>', style_center))
        story.append(Spacer(1, 0.2*inch))
    
    # PASO 5
    story.append(Paragraph("PASO 5: Configurar el Procesamiento en los Tornos", style_heading3))
    story.append(Paragraph("Configure el tiempo de procesamiento en cada torno:", style_normal))
    story.append(Paragraph("<b>Para Torno_1:</b>", style_normal))
    
    data = [
        ['Entity', 'Location', 'Operation'],
        ['Pieza', 'Torno_1', 'WAIT 12']
    ]
    
    t = Table(data, colWidths=[2*inch, 2*inch, 2*inch])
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
    story.append(Spacer(1, 0.1*inch))
    
    data = [
        ['Output', 'Destination', 'Rule', 'Move Logic'],
        ['Pieza', 'EXIT', 'FIRST 1', 'MOVE FOR 1']
    ]
    
    t = Table(data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch])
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
    
    story.append(Paragraph("<b>Para Torno_2:</b>", style_normal))
    
    data = [
        ['Entity', 'Location', 'Operation'],
        ['Pieza', 'Torno_2', 'WAIT 15']
    ]
    
    t = Table(data, colWidths=[2*inch, 2*inch, 2*inch])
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
    story.append(Spacer(1, 0.1*inch))
    
    data = [
        ['Output', 'Destination', 'Rule', 'Move Logic'],
        ['Pieza', 'EXIT', 'FIRST 1', 'MOVE FOR 1']
    ]
    
    t = Table(data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch])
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
    
    # Salto de página
    story.append(PageBreak())
    
    # PASO 6
    story.append(Paragraph("PASO 6: Configurar Opciones de Simulación", style_heading3))
    story.append(Paragraph("1. Vaya al menú <b>Simulation → Options</b>", style_normal))
    story.append(Paragraph("2. Configure los parámetros de simulación:", style_normal))
    story.append(Paragraph("• Time Units: Minutes", style_normal))
    story.append(Paragraph("• Distance Units: Feet", style_normal))
    story.append(Paragraph("• Run Length: 480 min (8 horas)", style_normal))
    story.append(Paragraph("• Warmup Period: 0 min", style_normal))
    
    # PASO 7
    story.append(Paragraph("PASO 7: Ejecutar la Simulación", style_heading3))
    story.append(Paragraph('1. Guarde el modelo con un nombre descriptivo (ej: "Ejemplo_6_5_Tornos.mod")', style_normal))
    story.append(Paragraph("2. Vaya al menú <b>Simulation → Run</b> o presione F10", style_normal))
    story.append(Paragraph("3. Observe la animación del proceso durante la simulación.", style_normal))
    story.append(Paragraph("4. Al finalizar, ProModel mostrará automáticamente el reporte de resultados.", style_normal))
    
    # PASO 8
    story.append(Paragraph("PASO 8: Analizar Resultados", style_heading3))
    story.append(Paragraph("Revise los siguientes indicadores en el reporte:", style_normal))
    story.append(Paragraph("<b>Location States:</b>", style_normal))
    story.append(Paragraph("• % Utilización de Torno_1", style_normal))
    story.append(Paragraph("• % Utilización de Torno_2", style_normal))
    story.append(Paragraph("• Contenido promedio del Almacén", style_normal))
    story.append(Paragraph("<b>Entity Activity:</b>", style_normal))
    story.append(Paragraph("• Tiempo promedio en el sistema", style_normal))
    story.append(Paragraph("• Tiempo promedio de espera", style_normal))
    story.append(Paragraph("• Número total de piezas procesadas", style_normal))
    
    # Salto de página
    story.append(PageBreak())
    
    # 3. VARIANTE
    story.append(Paragraph("3. VARIANTE: REGLA DE RUTEO PROBABILÍSTICA", style_heading2))
    story.append(Paragraph(
        "Para modificar el modelo de manera que 30% de las piezas sean procesadas en "
        "Torno_1 y 70% en Torno_2, siga estos pasos:",
        style_normal
    ))
    
    story.append(Paragraph("Modificar las Reglas de Ruteo", style_heading3))
    story.append(Paragraph("1. En la ventana Processing, haga clic en el botón <b>Rule</b> para la ruta hacia Torno_1", style_normal))
    story.append(Paragraph("2. En el cuadro de diálogo Routing Rule:", style_normal))
    story.append(Paragraph('• Seleccione la opción "Probability"', style_normal))
    story.append(Paragraph("• Ingrese 0.3 en el campo de texto", style_normal))
    story.append(Paragraph('• Asegúrese que "Start New Block" esté marcado', style_normal))
    story.append(Paragraph("• Haga clic en OK", style_normal))
    
    story.append(Paragraph("3. Haga clic en el botón <b>Rule</b> para la ruta hacia Torno_2", style_normal))
    story.append(Paragraph("4. En el cuadro de diálogo Routing Rule:", style_normal))
    story.append(Paragraph('• Seleccione la opción "Probability"', style_normal))
    story.append(Paragraph("• Ingrese 0.7 en el campo de texto", style_normal))
    story.append(Paragraph('• <b>IMPORTANTE:</b> Desmarque "Start New Block"', style_normal))
    story.append(Paragraph("• Haga clic en OK", style_normal))
    
    story.append(Paragraph("5. Ejecute nuevamente la simulación y compare los resultados.", style_normal))
    
    # Agregar imagen 3
    img3 = os.path.join(IMG_DIR, "captura_3.png")
    if os.path.exists(img3):
        story.append(Spacer(1, 0.2*inch))
        img = Image(img3, width=5.5*inch, height=5.5*inch*0.6)
        story.append(img)
        story.append(Paragraph('<i>Figura 3: Configuración de reglas de ruteo probabilísticas</i>', style_center))
        story.append(Spacer(1, 0.2*inch))
    
    # Salto de página
    story.append(PageBreak())
    
    # 4. OTRAS REGLAS
    story.append(Paragraph("4. OTRAS REGLAS DE RUTEO DISPONIBLES", style_heading2))
    story.append(Paragraph("ProModel ofrece diversas reglas de ruteo para diferentes escenarios:", style_normal))
    
    data = [
        ['Regla', 'Descripción'],
        ['First Available', 'Selecciona la primera localización con capacidad disponible'],
        ['By Turn', 'Rota la selección entre localizaciones disponibles'],
        ['Random', 'Selecciona aleatoriamente de forma uniforme'],
        ['Most Available', 'Selecciona la localización con mayor capacidad disponible'],
        ['Longest Unoccupied', 'Selecciona la localización con mayor tiempo desocupada'],
        ['Until Full', 'Selecciona la localización hasta que esté llena'],
        ['If Empty', 'Selecciona solo cuando la localización está vacía'],
        ['Probability', 'Selecciona según porcentajes asignados'],
        ['User Condition', 'Selecciona según condición booleana definida'],
        ['If Join Request', 'Requiere instrucción JOIN'],
        ['If Send', 'Requiere instrucción SEND'],
        ['If Load Request', 'Requiere instrucción LOAD'],
        ['As Alternate', 'Selecciona como alternativa si está disponible']
    ]
    
    t = Table(data, colWidths=[2*inch, 4*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP')
    ]))
    story.append(t)
    
    # Salto de página
    story.append(PageBreak())
    
    # 5. CONCLUSIONES
    story.append(Paragraph("5. CONCLUSIONES", style_heading2))
    
    story.append(Paragraph(
        "1. Las reglas de ruteo en ProModel permiten modelar diferentes estrategias de "
        "asignación de recursos en sistemas de manufactura.",
        style_normal
    ))
    
    story.append(Paragraph(
        "2. La regla FIRST es útil cuando se desea priorizar ciertas máquinas o estaciones "
        "de trabajo sobre otras.",
        style_normal
    ))
    
    story.append(Paragraph(
        "3. La regla Probability permite distribuir la carga de trabajo según porcentajes "
        "específicos, útil para balanceo de líneas.",
        style_normal
    ))
    
    story.append(Paragraph(
        "4. El análisis de utilización de recursos ayuda a identificar cuellos de botella "
        "y oportunidades de mejora en el proceso.",
        style_normal
    ))
    
    story.append(Paragraph(
        "5. La simulación permite evaluar diferentes escenarios sin afectar el sistema real, "
        "reduciendo riesgos y costos de implementación.",
        style_normal
    ))
    
    # 6. REFERENCIAS
    story.append(Paragraph("6. REFERENCIAS", style_heading2))
    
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
