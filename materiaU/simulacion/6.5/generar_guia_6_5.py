#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para generar la guía paso a paso del Ejemplo 6.5 - ProModel
Simulación de Sistemas
"""

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

# Rutas de archivos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_UNAJ = os.path.join(BASE_DIR, "..", "UNAJ.png")
LOGO_CARRERA = os.path.join(BASE_DIR, "..", "EPISS.png")
OUTPUT_DOCX = os.path.join(BASE_DIR, "Guia_Ejemplo_6_5_ProModel.docx")
IMG_DIR = os.path.join(BASE_DIR, "imagenes_extraidas")

def crear_portada(doc):
    """Crea la portada del documento"""
    
    # Logo UNAJ
    if os.path.exists(LOGO_UNAJ):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(LOGO_UNAJ, width=Inches(2.5))
    
    # Título principal
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("UNIVERSIDAD NACIONAL DE JULIACA")
    run.font.size = Pt(14)
    run.font.bold = True
    
    # Logo de la carrera
    if os.path.exists(LOGO_CARRERA):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(LOGO_CARRERA, width=Inches(2.0))
    
    # Carrera
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("ESCUELA PROFESIONAL DE INGENIERÍA DE SOFTWARE Y SISTEMAS")
    run.font.size = Pt(12)
    run.font.bold = True
    
    # Espacio
    doc.add_paragraph()
    
    # Título del trabajo
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("GUÍA PRÁCTICA\n")
    run.font.size = Pt(16)
    run.font.bold = True
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("EJEMPLO 6.5: SIMULACIÓN DE PROCESO DE TORNEADO\nCON REGLAS DE RUTEO EN PROMODEL")
    run.font.size = Pt(14)
    run.font.bold = True
    
    # Espacio
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Información del curso
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("CURSO: SIMULACIÓN DE SISTEMAS")
    run.font.size = Pt(12)
    run.font.bold = True
    
    # Docente
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("DOCENTE: McS. SAMUEL QUISPE MAMANI")
    run.font.size = Pt(11)
    
    # Estudiante
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("ESTUDIANTE: ELIAS RONALD TICONA CALLATA")
    run.font.size = Pt(11)
    
    # Espacio
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Fecha
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("JULIACA - PERÚ\n2026")
    run.font.size = Pt(11)
    
    # Salto de página
    doc.add_page_break()

def agregar_contenido(doc):
    """Agrega el contenido principal del documento"""
    
    # Título
    p = doc.add_heading('EJEMPLO 6.5: PROCESO DE MANUFACTURA CON REGLAS DE RUTEO', level=1)
    
    # Introducción
    doc.add_heading('1. DESCRIPCIÓN DEL PROBLEMA', level=2)
    
    p = doc.add_paragraph(
        "El proceso de manufactura consta de 2 tornos y un almacén donde las piezas "
        "esperan antes de ser procesadas. Los parámetros del sistema son:"
    )
    
    # Lista de parámetros
    doc.add_paragraph('Torno 1: Tiempo de proceso = 12 min/pieza', style='List Bullet')
    doc.add_paragraph('Torno 2: Tiempo de proceso = 15 min/pieza', style='List Bullet')
    doc.add_paragraph('Tasa de entrada: 6 piezas/hora con distribución de Poisson', style='List Bullet')
    doc.add_paragraph('Almacén: Capacidad infinita', style='List Bullet')
    
    p = doc.add_paragraph()
    p.add_run('Objetivo: ').bold = True
    p.add_run('Simular el proceso de torneado utilizando reglas de ruteo en ProModel.')
    
    # Paso a paso
    doc.add_heading('2. PROCEDIMIENTO PASO A PASO', level=2)
    
    # PASO 1
    doc.add_heading('PASO 1: Definir las Localizaciones', level=3)
    
    p = doc.add_paragraph('1. Abra ProModel y cree un nuevo modelo.')
    p = doc.add_paragraph('2. Vaya al menú ')
    p.add_run('Build → Locations').bold = True
    
    p = doc.add_paragraph('3. Defina las siguientes localizaciones con sus capacidades:')
    
    # Tabla de localizaciones
    table = doc.add_table(rows=4, cols=3)
    table.style = 'Light Grid Accent 1'
    
    # Encabezados
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Nombre'
    hdr_cells[1].text = 'Capacidad'
    hdr_cells[2].text = 'Unidades'
    
    # Datos
    table.rows[1].cells[0].text = 'Almacén'
    table.rows[1].cells[1].text = 'Infinite'
    table.rows[1].cells[2].text = '1'
    
    table.rows[2].cells[0].text = 'Torno_1'
    table.rows[2].cells[1].text = '1'
    table.rows[2].cells[2].text = '1'
    
    table.rows[3].cells[0].text = 'Torno_2'
    table.rows[3].cells[1].text = '1'
    table.rows[3].cells[2].text = '1'
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.add_run('Nota: ').bold = True
    p.add_run('La capacidad "Infinite" permite que el almacén reciba cualquier cantidad de piezas.')
    
    # Agregar imagen 1 (Locations)
    img1 = os.path.join(IMG_DIR, "captura_1.png")
    if os.path.exists(img1):
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img1, width=Inches(5.5))
        p = doc.add_paragraph('Figura 1: Ventana de definición de localizaciones en ProModel')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.italic = True
        p.runs[0].font.size = Pt(10)
    
    # PASO 2
    doc.add_heading('PASO 2: Definir la Entidad', level=3)
    
    p = doc.add_paragraph('1. Vaya al menú ')
    p.add_run('Build → Entities').bold = True
    
    p = doc.add_paragraph('2. Defina la entidad con los siguientes parámetros:')
    
    # Tabla de entidad
    table = doc.add_table(rows=2, cols=2)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Nombre'
    hdr_cells[1].text = 'Velocidad (fpm)'
    
    table.rows[1].cells[0].text = 'Pieza'
    table.rows[1].cells[1].text = '150'
    
    doc.add_paragraph()
    
    # PASO 3
    doc.add_heading('PASO 3: Programar las Llegadas', level=3)
    
    p = doc.add_paragraph('1. Vaya al menú ')
    p.add_run('Build → Arrivals').bold = True
    
    p = doc.add_paragraph('2. Configure la llegada de piezas al almacén:')
    
    # Tabla de llegadas
    table = doc.add_table(rows=2, cols=5)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Entity'
    hdr_cells[1].text = 'Location'
    hdr_cells[2].text = 'Qty each'
    hdr_cells[3].text = 'First Time'
    hdr_cells[4].text = 'Frequency'
    
    data_cells = table.rows[1].cells
    data_cells[0].text = 'Pieza'
    data_cells[1].text = 'Almacén'
    data_cells[2].text = '1'
    data_cells[3].text = '0'
    data_cells[4].text = 'E(10) min'
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.add_run('Explicación: ').bold = True
    p.add_run('La función E(10) representa una distribución exponencial con media de 10 minutos, '
              'equivalente a 6 piezas/hora (distribución de Poisson).')
    
    # PASO 4
    doc.add_heading('PASO 4: Configurar el Procesamiento y Ruteo', level=3)
    
    p = doc.add_paragraph('1. Vaya al menú ')
    p.add_run('Build → Processing').bold = True
    
    p = doc.add_paragraph('2. Configure el procesamiento desde el Almacén hacia los tornos:')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('En la sección Process:').bold = True
    
    # Tabla de proceso
    table = doc.add_table(rows=2, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Entity'
    hdr_cells[1].text = 'Location'
    hdr_cells[2].text = 'Operation'
    
    data_cells = table.rows[1].cells
    data_cells[0].text = 'Pieza'
    data_cells[1].text = 'Almacén'
    data_cells[2].text = '(dejar vacío)'
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.add_run('En la sección Routing:').bold = True
    
    # Tabla de ruteo
    table = doc.add_table(rows=3, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Output'
    hdr_cells[1].text = 'Destination'
    hdr_cells[2].text = 'Rule'
    hdr_cells[3].text = 'Move Logic'
    
    table.rows[1].cells[0].text = 'Pieza'
    table.rows[1].cells[1].text = 'Torno_1'
    table.rows[1].cells[2].text = 'FIRST 1'
    table.rows[1].cells[3].text = 'MOVE FOR 1'
    
    table.rows[2].cells[0].text = 'Pieza'
    table.rows[2].cells[1].text = 'Torno_2'
    table.rows[2].cells[2].text = 'FIRST 1'
    table.rows[2].cells[3].text = 'MOVE FOR 1'
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.add_run('Nota: ').bold = True
    p.add_run('La regla FIRST indica que la pieza se moverá al primer torno disponible. '
              'Si ambos están disponibles, se elegirá Torno_1.')
    
    # Agregar imagen 2 (Processing/Routing)
    img2 = os.path.join(IMG_DIR, "captura_2.png")
    if os.path.exists(img2):
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img2, width=Inches(5.5))
        p = doc.add_paragraph('Figura 2: Configuración de procesamiento y ruteo en ProModel')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.italic = True
        p.runs[0].font.size = Pt(10)
    
    # PASO 5
    doc.add_heading('PASO 5: Configurar el Procesamiento en los Tornos', level=3)
    
    p = doc.add_paragraph('Configure el tiempo de procesamiento en cada torno:')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Para Torno_1:').bold = True
    
    # Tabla Torno 1
    table = doc.add_table(rows=2, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Entity'
    hdr_cells[1].text = 'Location'
    hdr_cells[2].text = 'Operation'
    
    data_cells = table.rows[1].cells
    data_cells[0].text = 'Pieza'
    data_cells[1].text = 'Torno_1'
    data_cells[2].text = 'WAIT 12'
    
    doc.add_paragraph()
    
    # Routing Torno 1
    table = doc.add_table(rows=2, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Output'
    hdr_cells[1].text = 'Destination'
    hdr_cells[2].text = 'Rule'
    hdr_cells[3].text = 'Move Logic'
    
    data_cells = table.rows[1].cells
    data_cells[0].text = 'Pieza'
    data_cells[1].text = 'EXIT'
    data_cells[2].text = 'FIRST 1'
    data_cells[3].text = 'MOVE FOR 1'
    
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.add_run('Para Torno_2:').bold = True
    
    # Tabla Torno 2
    table = doc.add_table(rows=2, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Entity'
    hdr_cells[1].text = 'Location'
    hdr_cells[2].text = 'Operation'
    
    data_cells = table.rows[1].cells
    data_cells[0].text = 'Pieza'
    data_cells[1].text = 'Torno_2'
    data_cells[2].text = 'WAIT 15'
    
    doc.add_paragraph()
    
    # Routing Torno 2
    table = doc.add_table(rows=2, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Output'
    hdr_cells[1].text = 'Destination'
    hdr_cells[2].text = 'Rule'
    hdr_cells[3].text = 'Move Logic'
    
    data_cells = table.rows[1].cells
    data_cells[0].text = 'Pieza'
    data_cells[1].text = 'EXIT'
    data_cells[2].text = 'FIRST 1'
    data_cells[3].text = 'MOVE FOR 1'
    
    doc.add_paragraph()
    
    # PASO 6
    doc.add_heading('PASO 6: Configurar Opciones de Simulación', level=3)
    
    p = doc.add_paragraph('1. Vaya al menú ')
    p.add_run('Simulation → Options').bold = True
    
    p = doc.add_paragraph('2. Configure los parámetros de simulación:')
    
    doc.add_paragraph('Time Units: Minutes', style='List Bullet')
    doc.add_paragraph('Distance Units: Feet', style='List Bullet')
    doc.add_paragraph('Run Length: 480 min (8 horas)', style='List Bullet')
    doc.add_paragraph('Warmup Period: 0 min', style='List Bullet')
    
    # PASO 7
    doc.add_heading('PASO 7: Ejecutar la Simulación', level=3)
    
    p = doc.add_paragraph('1. Guarde el modelo con un nombre descriptivo (ej: "Ejemplo_6_5_Tornos.mod")')
    
    p = doc.add_paragraph('2. Vaya al menú ')
    p.add_run('Simulation → Run').bold = True
    p.add_run(' o presione F10')
    
    p = doc.add_paragraph('3. Observe la animación del proceso durante la simulación.')
    
    p = doc.add_paragraph('4. Al finalizar, ProModel mostrará automáticamente el reporte de resultados.')
    
    # PASO 8
    doc.add_heading('PASO 8: Analizar Resultados', level=3)
    
    p = doc.add_paragraph('Revise los siguientes indicadores en el reporte:')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Location States:').bold = True
    
    doc.add_paragraph('% Utilización de Torno_1', style='List Bullet')
    doc.add_paragraph('% Utilización de Torno_2', style='List Bullet')
    doc.add_paragraph('Contenido promedio del Almacén', style='List Bullet')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Entity Activity:').bold = True
    
    doc.add_paragraph('Tiempo promedio en el sistema', style='List Bullet')
    doc.add_paragraph('Tiempo promedio de espera', style='List Bullet')
    doc.add_paragraph('Número total de piezas procesadas', style='List Bullet')
    
    # Variante con probabilidades
    doc.add_page_break()
    doc.add_heading('3. VARIANTE: REGLA DE RUTEO PROBABILÍSTICA', level=2)
    
    p = doc.add_paragraph(
        'Para modificar el modelo de manera que 30% de las piezas sean procesadas en '
        'Torno_1 y 70% en Torno_2, siga estos pasos:'
    )
    
    doc.add_heading('Modificar las Reglas de Ruteo', level=3)
    
    p = doc.add_paragraph('1. En la ventana Processing, haga clic en el botón ')
    p.add_run('Rule').bold = True
    p.add_run(' para la ruta hacia Torno_1')
    
    p = doc.add_paragraph('2. En el cuadro de diálogo Routing Rule:')
    doc.add_paragraph('Seleccione la opción "Probability"', style='List Bullet')
    doc.add_paragraph('Ingrese 0.3 en el campo de texto', style='List Bullet')
    doc.add_paragraph('Asegúrese que "Start New Block" esté marcado', style='List Bullet')
    doc.add_paragraph('Haga clic en OK', style='List Bullet')
    
    p = doc.add_paragraph('3. Haga clic en el botón ')
    p.add_run('Rule').bold = True
    p.add_run(' para la ruta hacia Torno_2')
    
    p = doc.add_paragraph('4. En el cuadro de diálogo Routing Rule:')
    doc.add_paragraph('Seleccione la opción "Probability"', style='List Bullet')
    doc.add_paragraph('Ingrese 0.7 en el campo de texto', style='List Bullet')
    doc.add_paragraph('IMPORTANTE: Desmarque "Start New Block"', style='List Bullet')
    doc.add_paragraph('Haga clic en OK', style='List Bullet')
    
    p = doc.add_paragraph('5. Ejecute nuevamente la simulación y compare los resultados.')
    
    # Agregar imagen 3 (Routing Rule con probabilidades)
    img3 = os.path.join(IMG_DIR, "captura_3.png")
    if os.path.exists(img3):
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img3, width=Inches(5.5))
        p = doc.add_paragraph('Figura 3: Configuración de reglas de ruteo probabilísticas')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.italic = True
        p.runs[0].font.size = Pt(10)
    
    # Otras reglas de ruteo
    doc.add_heading('4. OTRAS REGLAS DE RUTEO DISPONIBLES', level=2)
    
    p = doc.add_paragraph('ProModel ofrece diversas reglas de ruteo para diferentes escenarios:')
    
    doc.add_paragraph()
    
    # Tabla de reglas
    table = doc.add_table(rows=14, cols=2)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Regla'
    hdr_cells[1].text = 'Descripción'
    
    reglas = [
        ('First Available', 'Selecciona la primera localización con capacidad disponible'),
        ('By Turn', 'Rota la selección entre localizaciones disponibles'),
        ('Random', 'Selecciona aleatoriamente de forma uniforme'),
        ('Most Available', 'Selecciona la localización con mayor capacidad disponible'),
        ('Longest Unoccupied', 'Selecciona la localización con mayor tiempo desocupada'),
        ('Until Full', 'Selecciona la localización hasta que esté llena'),
        ('If Empty', 'Selecciona solo cuando la localización está vacía'),
        ('Probability', 'Selecciona según porcentajes asignados'),
        ('User Condition', 'Selecciona según condición booleana definida'),
        ('If Join Request', 'Requiere instrucción JOIN'),
        ('If Send', 'Requiere instrucción SEND'),
        ('If Load Request', 'Requiere instrucción LOAD'),
        ('As Alternate', 'Selecciona como alternativa si está disponible')
    ]
    
    for i, (regla, desc) in enumerate(reglas, start=1):
        table.rows[i].cells[0].text = regla
        table.rows[i].cells[1].text = desc
    
    # Conclusiones
    doc.add_page_break()
    doc.add_heading('5. CONCLUSIONES', level=2)
    
    doc.add_paragraph(
        '1. Las reglas de ruteo en ProModel permiten modelar diferentes estrategias de '
        'asignación de recursos en sistemas de manufactura.'
    )
    
    doc.add_paragraph(
        '2. La regla FIRST es útil cuando se desea priorizar ciertas máquinas o estaciones '
        'de trabajo sobre otras.'
    )
    
    doc.add_paragraph(
        '3. La regla Probability permite distribuir la carga de trabajo según porcentajes '
        'específicos, útil para balanceo de líneas.'
    )
    
    doc.add_paragraph(
        '4. El análisis de utilización de recursos ayuda a identificar cuellos de botella '
        'y oportunidades de mejora en el proceso.'
    )
    
    doc.add_paragraph(
        '5. La simulación permite evaluar diferentes escenarios sin afectar el sistema real, '
        'reduciendo riesgos y costos de implementación.'
    )
    
    # Referencias
    doc.add_heading('6. REFERENCIAS', level=2)
    
    p = doc.add_paragraph()
    p.add_run('ProModel Corporation. (2023). ').italic = True
    p.add_run('ProModel User Guide. ')
    p.add_run('ProModel Corporation.')
    
    p = doc.add_paragraph()
    p.add_run('Harrell, C., Ghosh, B. K., & Bowden, R. (2012). ').italic = True
    p.add_run('Simulation Using ProModel (3rd ed.). ')
    p.add_run('McGraw-Hill.')

def main():
    """Función principal"""
    print("Generando documento...")
    
    # Crear documento
    doc = Document()
    
    # Configurar márgenes
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
    
    # Crear portada
    print("Creando portada...")
    crear_portada(doc)
    
    # Agregar contenido
    print("Agregando contenido...")
    agregar_contenido(doc)
    
    # Guardar documento
    print(f"Guardando documento en: {OUTPUT_DOCX}")
    doc.save(OUTPUT_DOCX)
    
    print("✓ Documento DOCX generado exitosamente!")
    print(f"  Archivo: {OUTPUT_DOCX}")
    
    return OUTPUT_DOCX

if __name__ == "__main__":
    main()
