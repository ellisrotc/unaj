#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para generar la guía paso a paso del Ejemplo 6.4 - ProModel
Simulación de Sistemas - Utilización de Turnos
"""

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

# Rutas de archivos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_UNAJ = os.path.join(BASE_DIR, "UNAJ.png")
LOGO_CARRERA = os.path.join(BASE_DIR, "EPISS.png")
OUTPUT_DOCX = os.path.join(BASE_DIR, "Guia_Ejemplo_6_4_ProModel.docx")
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
    run = p.add_run("EJEMPLO 6.4: SIMULACIÓN DE TIENDA DE COMPUTADORAS\nCON UTILIZACIÓN DE TURNOS EN PROMODEL")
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
    
    # Semestre
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("8VO SEMESTRE - CICLO 2026-I")
    run.font.size = Pt(11)
    
    # Espacio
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
    p = doc.add_heading('EJEMPLO 6.4: TIENDA DE COMPUTADORAS CON TURNOS DE TRABAJO', level=1)
    
    # Introducción
    doc.add_heading('1. DESCRIPCIÓN DEL PROBLEMA', level=2)
    
    p = doc.add_paragraph(
        "Los clientes compran computadoras en cierta tienda. Hay tres tipos de clientes:"
    )
    
    # Lista de tipos de clientes
    doc.add_paragraph('40% compra computadoras económicas', style='List Bullet')
    doc.add_paragraph('50% compra computadoras estándar', style='List Bullet')
    doc.add_paragraph('10% compra computadoras de última generación', style='List Bullet')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Parámetros del sistema:').bold = True
    
    doc.add_paragraph('Tiempo entre arribos: Exponencial con media de 16 minutos', style='List Bullet')
    doc.add_paragraph('Tiempo de compra económica: Uniforme entre 8 y 12 minutos', style='List Bullet')
    doc.add_paragraph('Tiempo de compra estándar: Uniforme entre 10 y 16 minutos', style='List Bullet')
    doc.add_paragraph('Tiempo de compra última generación: Uniforme entre 14 y 22 minutos', style='List Bullet')
    doc.add_paragraph('La tienda tiene un solo dependiente', style='List Bullet')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Horario de atención:').bold = True
    
    doc.add_paragraph('Lunes a viernes: 9:00 a 13:00 h y 15:00 a 20:00 h', style='List Bullet')
    doc.add_paragraph('Sábado: 9:00 a 14:00 h', style='List Bullet')
    doc.add_paragraph('Domingo: Cerrado', style='List Bullet')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Objetivo: ').bold = True
    p.add_run('Simular el modelo durante un mes para encontrar el tiempo promedio de espera antes de ser atendido.')
    
    # Paso a paso
    doc.add_heading('2. PROCEDIMIENTO PASO A PASO', level=2)
    
    # PASO 1
    doc.add_heading('PASO 1: Definir las Localizaciones', level=3)
    
    p = doc.add_paragraph('1. Abra ProModel y cree un nuevo modelo.')
    p = doc.add_paragraph('2. Vaya al menú ')
    p.add_run('Build → Locations').bold = True
    
    p = doc.add_paragraph('3. Defina las siguientes localizaciones:')
    
    # Tabla de localizaciones
    table = doc.add_table(rows=4, cols=3)
    table.style = 'Light Grid Accent 1'
    
    # Encabezados
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Nombre'
    hdr_cells[1].text = 'Capacidad'
    hdr_cells[2].text = 'Unidades'
    
    # Datos
    table.rows[1].cells[0].text = 'Puerta'
    table.rows[1].cells[1].text = '1'
    table.rows[1].cells[2].text = '1'
    
    table.rows[2].cells[0].text = 'Espera'
    table.rows[2].cells[1].text = 'Infinite'
    table.rows[2].cells[2].text = '1'
    
    table.rows[3].cells[0].text = 'Venta'
    table.rows[3].cells[1].text = '1'
    table.rows[3].cells[2].text = '1'
    
    doc.add_paragraph()
    
    # PASO 2
    doc.add_heading('PASO 2: Definir las Entidades', level=3)
    
    p = doc.add_paragraph('1. Vaya al menú ')
    p.add_run('Build → Entities').bold = True
    
    p = doc.add_paragraph('2. Defina las siguientes entidades:')
    
    # Tabla de entidades
    table = doc.add_table(rows=5, cols=2)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Nombre'
    hdr_cells[1].text = 'Velocidad (fpm)'
    
    table.rows[1].cells[0].text = 'Clientes'
    table.rows[1].cells[1].text = '150'
    
    table.rows[2].cells[0].text = 'Pobres'
    table.rows[2].cells[1].text = '150'
    
    table.rows[3].cells[0].text = 'Ricos'
    table.rows[3].cells[1].text = '150'
    
    table.rows[4].cells[0].text = 'Magnates'
    table.rows[4].cells[1].text = '150'
    
    doc.add_paragraph()
    
    # PASO 3
    doc.add_heading('PASO 3: Programar las Llegadas', level=3)
    
    p = doc.add_paragraph('1. Vaya al menú ')
    p.add_run('Build → Arrivals').bold = True
    
    p = doc.add_paragraph('2. Configure la llegada de clientes:')
    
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
    data_cells[0].text = 'Clientes'
    data_cells[1].text = 'Puerta'
    data_cells[2].text = '1'
    data_cells[3].text = '0'
    data_cells[4].text = 'E(16) min'
    
    doc.add_paragraph()
    
    # Agregar imagen 1 (Arrivals)
    img1 = os.path.join(IMG_DIR, "captura_1.png")
    if os.path.exists(img1):
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img1, width=Inches(5.5))
        p = doc.add_paragraph('Figura 1: Configuración de arribos de clientes')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.italic = True
        p.runs[0].font.size = Pt(10)
    
    # PASO 4
    doc.add_page_break()
    doc.add_heading('PASO 4: Configurar el Procesamiento y Ruteo', level=3)
    
    p = doc.add_paragraph('1. Vaya al menú ')
    p.add_run('Build → Processing').bold = True
    
    p = doc.add_paragraph('2. Configure el procesamiento desde la Puerta:')
    p = doc.add_paragraph('Los clientes entran por la Puerta y se dividen en tres tipos según probabilidades:')
    
    doc.add_paragraph('40% se convierten en "Pobres" (computadoras económicas)', style='List Bullet')
    doc.add_paragraph('50% se convierten en "Ricos" (computadoras estándar)', style='List Bullet')
    doc.add_paragraph('10% se convierten en "Magnates" (computadoras de última generación)', style='List Bullet')
    
    doc.add_paragraph()
    p = doc.add_paragraph('3. Todos los tipos de clientes pasan a la localización "Espera"')
    
    doc.add_paragraph()
    p = doc.add_paragraph('4. Desde "Espera" van a "Venta" donde son atendidos:')
    
    doc.add_paragraph('Pobres: WAIT U(8,2) min (Uniforme entre 8 y 12 minutos)', style='List Bullet')
    doc.add_paragraph('Ricos: WAIT U(10,3) min (Uniforme entre 10 y 16 minutos)', style='List Bullet')
    doc.add_paragraph('Magnates: WAIT U(14,4) min (Uniforme entre 14 y 22 minutos)', style='List Bullet')
    
    # Agregar imagen 2 (Processing)
    img2 = os.path.join(IMG_DIR, "captura_2.png")
    if os.path.exists(img2):
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img2, width=Inches(5.5))
        p = doc.add_paragraph('Figura 2: Lógica de la ruta de los clientes')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.italic = True
        p.runs[0].font.size = Pt(10)
    
    # Agregar imagen 3 (Layout)
    img3 = os.path.join(IMG_DIR, "captura_3.png")
    if os.path.exists(img3):
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img3, width=Inches(5.0))
        p = doc.add_paragraph('Figura 3: Esquematización del modelo')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.italic = True
        p.runs[0].font.size = Pt(10)
    
    # PASO 5 - TURNOS
    doc.add_page_break()
    doc.add_heading('PASO 5: Definir el Horario de Trabajo (Turnos)', level=3)
    
    p = doc.add_paragraph()
    p.add_run('Este es el paso más importante del ejercicio. ').bold = True
    p.add_run('ProModel permite programar turnos de trabajo y descansos para simular horarios reales.')
    
    doc.add_paragraph()
    p = doc.add_paragraph('1. Active el editor de turnos: ')
    p.add_run('Build → Shifts → Define').bold = True
    
    p = doc.add_paragraph('2. Se abrirá un calendario semanal donde podrá definir los horarios.')
    
    # Agregar imagen 4 (Shift Editor)
    img4 = os.path.join(IMG_DIR, "captura_4.png")
    if os.path.exists(img4):
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img4, width=Inches(5.5))
        p = doc.add_paragraph('Figura 4: Editor de turnos')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.italic = True
        p.runs[0].font.size = Pt(10)
    
    doc.add_paragraph()
    p = doc.add_paragraph('3. Verifique que el icono con la taza de café permanezca ')
    p.add_run('resaltado (desactivado)').bold = True
    
    p = doc.add_paragraph('4. Seleccione un día y deslice el ratón de izquierda a derecha manteniendo oprimido el botón izquierdo. El área se cubrirá de color azul (horario de trabajo).')
    
    p = doc.add_paragraph('5. Oprima el icono con la taza de café para ')
    p.add_run('activar el proceso de descansos').bold = True
    
    p = doc.add_paragraph('6. Deslice nuevamente el ratón cubriendo el horario donde NO se trabajará. Se superpondrá un área de color rojo (descansos).')
    
    p = doc.add_paragraph()
    p.add_run('Importante: ').bold = True
    p.add_run('El área roja siempre debe quedar arriba del área azul. Si no es así, el editor marcará error.')
    
    # Agregar imagen 5 (Horario lunes)
    img5 = os.path.join(IMG_DIR, "captura_5.png")
    if os.path.exists(img5):
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img5, width=Inches(5.5))
        p = doc.add_paragraph('Figura 5: Horario de descansos del lunes')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.italic = True
        p.runs[0].font.size = Pt(10)
    
    doc.add_paragraph()
    p = doc.add_paragraph('7. Repita el proceso para todos los días de la semana:')
    
    doc.add_paragraph('Lunes a viernes: Trabajo de 9:00-13:00 y 15:00-20:00 (descanso 13:00-15:00)', style='List Bullet')
    doc.add_paragraph('Sábado: Trabajo de 9:00-14:00', style='List Bullet')
    doc.add_paragraph('Domingo: Todo el día cerrado (área roja completa)', style='List Bullet')
    
    p = doc.add_paragraph()
    p.add_run('Tip: ').bold = True
    p.add_run('Puede usar la opción Edit → Duplicate para copiar la estructura de un día a otros días.')
    
    # Agregar imagen 6 (Programación completa)
    img6 = os.path.join(IMG_DIR, "captura_6.png")
    if os.path.exists(img6):
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img6, width=Inches(5.5))
        p = doc.add_paragraph('Figura 6: Programación completa de los turnos')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.italic = True
        p.runs[0].font.size = Pt(10)
    
    doc.add_paragraph()
    p = doc.add_paragraph('8. Guarde el archivo de turnos: ')
    p.add_run('File → Save As').bold = True
    p.add_run(' con extensión .SFT (ejemplo: "horario_tienda.sft")')
    
    # PASO 6
    doc.add_page_break()
    doc.add_heading('PASO 6: Asignar Turnos a las Localizaciones', level=3)
    
    p = doc.add_paragraph('1. Active la opción: ')
    p.add_run('Build → Shifts → Assign').bold = True
    
    p = doc.add_paragraph('2. En el campo ')
    p.add_run('Locations').bold = True
    p.add_run(' seleccione las localizaciones ')
    p.add_run('Puerta').bold = True
    p.add_run(' y ')
    p.add_run('Venta').bold = True
    
    p = doc.add_paragraph('3. En el campo ')
    p.add_run('Shift Files').bold = True
    p.add_run(' busque la ruta donde guardó el archivo .SFT')
    
    p = doc.add_paragraph()
    p.add_run('Nota: ').bold = True
    p.add_run('La localización "Espera" NO debe tener turnos asignados, ya que los clientes pueden esperar aunque la tienda esté cerrada.')
    
    # Agregar imagen 7 (Asignación de turnos)
    img7 = os.path.join(IMG_DIR, "captura_7.png")
    if os.path.exists(img7):
        doc.add_paragraph()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img7, width=Inches(5.5))
        p = doc.add_paragraph('Figura 7: Asignación de los turnos a las localizaciones')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.italic = True
        p.runs[0].font.size = Pt(10)
    
    # PASO 7
    doc.add_heading('PASO 7: Configurar Opciones de Simulación', level=3)
    
    p = doc.add_paragraph('1. Vaya al menú ')
    p.add_run('Simulation → Options').bold = True
    
    p = doc.add_paragraph('2. En la sección ')
    p.add_run('Run Length').bold = True
    p.add_run(' seleccione la opción ')
    p.add_run('Calendar Date').bold = True
    
    p = doc.add_paragraph('3. Con los botones ')
    p.add_run('Sim. Begin').bold = True
    p.add_run(' y ')
    p.add_run('Sim. End').bold = True
    p.add_run(' defina:')
    
    doc.add_paragraph('Fecha de inicio: Primer día del mes', style='List Bullet')
    doc.add_paragraph('Fecha de fin: Último día del mes (30 días después)', style='List Bullet')
    
    p = doc.add_paragraph()
    p.add_run('Nota: ').bold = True
    p.add_run('El reloj de simulación correrá en esquema semanal, respetando los horarios definidos.')
    
    # PASO 8
    doc.add_heading('PASO 8: Ejecutar la Simulación', level=3)
    
    p = doc.add_paragraph('1. Guarde el modelo con un nombre descriptivo')
    
    p = doc.add_paragraph('2. Vaya al menú ')
    p.add_run('Simulation → Run').bold = True
    p.add_run(' o presione F10')
    
    p = doc.add_paragraph('3. Observe la animación durante la simulación')
    
    p = doc.add_paragraph('4. Al finalizar aparecerá un aviso de ')
    p.add_run('Failed Arrivals').bold = True
    p.add_run('. Esto es normal, ya que los clientes que llegaron mientras la tienda estaba cerrada fueron rechazados.')
    
    # PASO 9
    doc.add_heading('PASO 9: Analizar Resultados', level=3)
    
    p = doc.add_paragraph('Revise los siguientes indicadores en el reporte:')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Tiempo promedio de espera por tipo de cliente:').bold = True
    
    doc.add_paragraph('Pobres (computadoras económicas)', style='List Bullet')
    doc.add_paragraph('Ricos (computadoras estándar)', style='List Bullet')
    doc.add_paragraph('Magnates (computadoras de última generación)', style='List Bullet')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Otros indicadores importantes:').bold = True
    
    doc.add_paragraph('% Utilización del dependiente (localización Venta)', style='List Bullet')
    doc.add_paragraph('Número de clientes atendidos por tipo', style='List Bullet')
    doc.add_paragraph('Número de clientes rechazados (Failed Arrivals)', style='List Bullet')
    doc.add_paragraph('Tiempo promedio en el sistema', style='List Bullet')
    
    # Conclusiones
    doc.add_page_break()
    doc.add_heading('3. CONCLUSIONES', level=2)
    
    doc.add_paragraph(
        '1. La utilización de turnos en ProModel permite simular horarios de trabajo reales, '
        'incluyendo descansos, cambios de turno y días no laborables.'
    )
    
    doc.add_paragraph(
        '2. El editor de turnos (Shift Editor) ofrece una interfaz visual intuitiva para '
        'programar horarios semanales complejos.'
    )
    
    doc.add_paragraph(
        '3. Los "Failed Arrivals" son normales cuando se simulan horarios de atención, ya que '
        'representan clientes que llegaron fuera del horario de atención.'
    )
    
    doc.add_paragraph(
        '4. La simulación con fechas calendario (Calendar Date) permite analizar el comportamiento '
        'del sistema durante períodos específicos (días, semanas, meses).'
    )
    
    doc.add_paragraph(
        '5. El análisis del tiempo de espera por tipo de cliente permite identificar si algún '
        'segmento está siendo desatendido y requiere atención especial.'
    )
    
    doc.add_paragraph(
        '6. Este tipo de simulación es útil para evaluar si se necesita contratar más personal '
        'o ajustar los horarios de atención para mejorar el servicio.'
    )
    
    # Referencias
    doc.add_heading('4. REFERENCIAS', level=2)
    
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
