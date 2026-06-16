#!/usr/bin/env python3
"""
Genera Entregable 1 - Sprint 0
Sistema ERP – Módulo de Gestión Financiera y Contable
UNAJ – Taller de Procesos ERP 2026
Salida: DOCX + PDF
"""
import os, base64
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE_DIR = "/home/elias/unaj/calidad/apaquarto/materiaU/ERP"
OUT_DIR  = os.path.join(BASE_DIR, "output")
UNAJ_IMG = os.path.join(BASE_DIR, "UNAJ.png")
SIST_IMG = os.path.join(BASE_DIR, "SISTEMAS.jpg.jpeg")
os.makedirs(OUT_DIR, exist_ok=True)

BLUE  = RGBColor(0x1F, 0x5C, 0x99)
LBLUE = RGBColor(0x2E, 0x74, 0xB5)
GREY  = RGBColor(0x40, 0x40, 0x40)

# ─────────────────────────────────────────────────────────────
#  HELPERS  DOCX
# ─────────────────────────────────────────────────────────────
def _border_para(para, side, color="000000", sz="6"):
    pPr  = para._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    el   = OxmlElement(f"w:{side}")
    el.set(qn("w:val"),   "single")
    el.set(qn("w:sz"),    sz)
    el.set(qn("w:space"), "1")
    el.set(qn("w:color"), color)
    pBdr.append(el)
    pPr.append(pBdr)

def _shade_para(para, fill_hex):
    pPr = para._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"),   "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"),  fill_hex)
    pPr.append(shd)

def _page_num_field(run):
    for tag, text in [("begin", None), (None, "PAGE"), ("end", None)]:
        el = OxmlElement("w:fldChar" if tag else "w:instrText")
        if tag:
            el.set(qn("w:fldCharType"), tag)
        else:
            el.text = text
        run._r.append(el)

def setup_section(section):
    section.top_margin    = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin   = Cm(3.0)
    section.right_margin  = Cm(2.54)

def add_running_header(section):
    hdr = section.header
    hdr.is_linked_to_previous = False
    for p in hdr.paragraphs:
        p.clear()
    p = hdr.paragraphs[0]
    r = p.add_run("UNIVERSIDAD NACIONAL DE JULIACA")
    r.bold = True; r.font.size = Pt(8)
    p.add_run("\nFACULTAD CIENCIAS DE LA INGENIERÍA").font.size = Pt(8)
    p.add_run("\nESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS").font.size = Pt(8)
    _border_para(p, "bottom")

def add_running_footer(section):
    ftr = section.footer
    ftr.is_linked_to_previous = False
    for p in ftr.paragraphs:
        p.clear()
    p = ftr.paragraphs[0]
    _border_para(p, "top")
    r1 = p.add_run("CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP\n"
                   "DOCENTE: M.SC. JUAN CARLOS PINTO L.")
    r1.font.size = Pt(8)
    p.add_run("\t\t\t\t\t")
    r2 = p.add_run("P á g i n a  ")
    r2.font.size = Pt(8)
    r3 = p.add_run()
    r3.font.size = Pt(8)
    _page_num_field(r3)

def h1(doc, text):
    p = doc.add_heading(text, level=1)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for r in p.runs:
        r.font.color.rgb = BLUE; r.bold = True; r.font.size = Pt(14)
    return p

def h2(doc, text):
    p = doc.add_heading(text, level=2)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for r in p.runs:
        r.font.color.rgb = LBLUE; r.bold = True; r.font.size = Pt(12)
    return p

def body(doc, text, indent=False):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if indent:
        p.paragraph_format.left_indent = Cm(1.5)
    for r in p.runs:
        r.font.size = Pt(11)
    return p

def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Cm(1.5)
    r = p.add_run(text)
    r.font.size = Pt(11)
    return p

def italic_note(doc, text):
    p = body(doc, text, indent=True)
    for r in p.runs:
        r.italic = True; r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(0x60, 0x60, 0x60)

def make_table(doc, headers, rows, col_widths_cm=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = h
        r = c.paragraphs[0].runs[0]
        r.bold = True; r.font.size = Pt(9)
    for row_data in rows:
        rc = t.add_row().cells
        for i, val in enumerate(row_data):
            rc[i].text = val
            if rc[i].paragraphs[0].runs:
                rc[i].paragraphs[0].runs[0].font.size = Pt(8)
    if col_widths_cm:
        for row in t.rows:
            for i, w in enumerate(col_widths_cm):
                if i < len(row.cells):
                    row.cells[i].width = Cm(w)
    return t

# ─────────────────────────────────────────────────────────────
#  BUILD DOCX
# ─────────────────────────────────────────────────────────────
def build_docx():
    doc = Document()
    setup_section(doc.sections[0])

    # ── PORTADA ────────────────────────────────────────────────
    # encabezado azul simulado
    cover_hdr = doc.add_paragraph()
    _shade_para(cover_hdr, "1F5C99")
    cover_hdr.paragraph_format.space_before = Pt(0)
    cover_hdr.paragraph_format.space_after  = Pt(0)
    rr = cover_hdr.add_run("\n\n\n")
    rr.font.size = Pt(28)

    doc.add_paragraph()

    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rt = t.add_run("ENTREGABLE 1:\nDOCUMENTACIÓN INICIAL DEL PROYECTO DE SOFTWARE –\nSPRINT 0 Y ANÁLISIS TÉCNICO")
    rt.font.size = Pt(20); rt.font.color.rgb = BLUE; rt.bold = True

    s = doc.add_paragraph()
    s.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rs = s.add_run(
        "APLICACIÓN DE INGENIERÍA DE SOFTWARE EN EL DESARROLLO DEL\n"
        "SISTEMA ERP – MÓDULO DE GESTIÓN FINANCIERA Y CONTABLE\n"
        "UTILIZANDO SCRUM PARA EL CURSO TALLER DE PROCESOS ERP"
    )
    rs.font.size = Pt(10); rs.font.color.rgb = GREY

    for _ in range(4):
        doc.add_paragraph()

    info = doc.add_paragraph()
    info.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    rl = info.add_run("Descripción breve\n")
    rl.font.color.rgb = BLUE; rl.bold = True; rl.font.size = Pt(10)
    ri = info.add_run(
        "Curso: Taller de Procesos ERP\n"
        "Ciclo académico: 2026-I\n"
        "Integrantes del equipo Sprint:\n"
        "1. Alvis Danival Quispe Huayta\n"
        "2. Elias Ronald Ticona Callata\n"
        "3. Luis Fernando Cutiri Vilca\n"
        "4. Edison David Supo Cruz\n\n"
        "Fecha: 2026-1\n\n"
        "M.Sc. Juan Carlos Pinto Larico\n"
        "Docente"
    )
    ri.font.size = Pt(10)

    # nueva sección con encabezado/pie
    doc.add_page_break()
    sec = doc.sections[0]
    add_running_header(sec)
    add_running_footer(sec)

    # ── RESUMEN ────────────────────────────────────────────────
    h1(doc, "Resumen")
    body(doc,
        "El presente documento constituye el Entregable 1 del proyecto ERP desarrollado en el curso "
        "Taller de Procesos ERP de la Escuela Profesional de Ingeniería de Software y Sistemas de la "
        "Universidad Nacional de Juliaca. El proyecto consiste en el diseño e implementación del Módulo "
        "de Gestión Financiera y Contable de un sistema ERP modular, aplicando la metodología ágil Scrum."
    )
    body(doc,
        "El módulo abarca dos subsistemas: el Sistema de Planillas, para el cálculo automático de sueldos, "
        "beneficios y descuentos, y la generación de reportes de pago; y el Sistema Contable SUNAT, que "
        "incluye el Libro de Compras, Libro de Ventas, integración con la normativa tributaria y generación "
        "de reportes financieros y balances contables."
    )
    body(doc,
        "El equipo está conformado por cuatro integrantes: Alvis Danival Quispe Huayta (Sprint – Analista "
        "de Requisitos), Elias Ronald Ticona Callata (Backend – Desarrollador de Lógica de Aplicación), "
        "Luis Fernando Cutiri Vilca (Frontend – Diseñador de Interfaz de Usuario) y Edison David Supo Cruz "
        "(Arquitecto y Administrador de Base de Datos). El sistema será desarrollado en C# con PostgreSQL."
    )
    body(doc,
        "Este documento presenta la planificación del Sprint 0 con la identificación de requisitos "
        "funcionales y no funcionales, los diagramas UML por rol, el backlog inicial del producto y los "
        "anexos técnicos requeridos para el inicio del desarrollo del módulo financiero."
    )
    doc.add_page_break()

    # ── TABLA DE CONTENIDO ─────────────────────────────────────
    h1(doc, "Contenido")
    toc = [
        ("Resumen", "1"), ("Introducción", "2"), ("Objetivo", "3"),
        ("    Objetivo general", "3"), ("    Objetivos específicos", "3"),
        ("Visión del Producto", "4"), ("    Modelo de Sistema", "4"),
        ("    Variables del Sistema", "4"), ("    Relaciones Causales", "4"),
        ("    Retroalimentación", "5"), ("    Modelo Dinámico Simplificado", "5"),
        ("    Indicadores de Desempeño", "5"),
        ("Planificación – Sprint 0", "6"), ("    Roles del equipo Scrum", "6"),
        ("    Backlog inicial del producto", "6"),
        ("Análisis de Requisitos", "7"), ("    Requisitos funcionales", "7"),
        ("    Requisitos no funcionales", "8"),
        ("Diagramas UML", "9"), ("    Diagrama de Casos de Uso", "9"),
        ("    Diagrama de Clases", "9"), ("    Diagrama de Secuencia", "10"),
        ("    Diagrama Entidad Relaciones", "10"), ("    Diagrama de Objetos", "10"),
        ("Referencias", "11"), ("Entregables del Sprint 0", "12"),
        ("Anexo 1: Hoja de Identificación del Proyecto", "13"),
        ("Anexo 2: Hoja de Diseño Técnico", "14"),
        ("Anexo 3: Identificación de Requisitos Funcionales", "15"),
        ("Anexo 4: Definición de Requisitos No Funcionales", "16"),
        ("Anexo 5: Documento con visión del producto", "17"),
    ]
    for item, pg in toc:
        p = doc.add_paragraph()
        r1 = p.add_run(item)
        r1.font.size = Pt(11)
        if not item.startswith("    "):
            r1.font.color.rgb = BLUE
        r2 = p.add_run(f"\t{pg}")
        r2.font.size = Pt(11)
        if not item.startswith("    "):
            r2.font.color.rgb = BLUE
        p.paragraph_format.tab_stops.add_tab_stop(Inches(5.5))
    doc.add_page_break()

    # ── INTRODUCCIÓN ───────────────────────────────────────────
    h1(doc, "Introducción")
    body(doc,
        "El presente proyecto corresponde al desarrollo del Módulo de Gestión Financiera y Contable "
        "del Sistema ERP modular en el marco del curso Taller de Procesos ERP de la Escuela Profesional "
        "de Ingeniería de Software y Sistemas de la Universidad Nacional de Juliaca.", indent=True
    )
    body(doc,
        "Proyecto: Sistema ERP – Módulo de Gestión Financiera y Contable.", indent=True)
    body(doc,
        "Alcance: Aplicación de escritorio en C# con interfaz gráfica para la gestión automatizada de "
        "planillas salariales (AFP, ONP, CTS, gratificaciones) y la administración contable bajo la "
        "normativa tributaria SUNAT, con base de datos PostgreSQL.", indent=True
    )
    doc.add_page_break()

    # ── OBJETIVO ───────────────────────────────────────────────
    h1(doc, "Objetivo")
    h2(doc, "Objetivo general")
    body(doc,
        "Aplicar los procesos, técnicas y herramientas de la ingeniería de software en el desarrollo "
        "del Módulo de Gestión Financiera y Contable del sistema ERP, bajo la metodología ágil Scrum, "
        "para automatizar el cálculo de planillas, la gestión contable y el cumplimiento de la normativa "
        "tributaria SUNAT en organizaciones empresariales peruanas.", indent=True
    )
    h2(doc, "Objetivos específicos")
    for i, obj in enumerate([
        "Elaborar la especificación de requisitos del módulo financiero (funcionales y no funcionales) "
        "mediante historias de usuario y criterios de aceptación, gestionándolos en un backlog de producto bajo Scrum.",
        "Diseñar la arquitectura del software del módulo (capas: presentación en C#, lógica de negocio, "
        "acceso a datos en PostgreSQL) y documentarla con diagramas UML (clases, secuencia, entidad-relaciones).",
        "Implementar el módulo de planillas con cálculo automático de sueldos, beneficios (CTS, "
        "gratificaciones) y descuentos (AFP, ONP), aplicando control de versiones con Git.",
        "Implementar el módulo contable SUNAT con generación automatizada del Libro de Compras, "
        "Libro de Ventas y reportes financieros, garantizando el cumplimiento de la normativa tributaria.",
    ], 1):
        p = doc.add_paragraph(f"{i}) {obj}")
        p.paragraph_format.left_indent = Cm(1.5)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    doc.add_page_break()

    # ── VISIÓN DEL PRODUCTO ────────────────────────────────────
    h1(doc, "Visión del Producto")
    body(doc,
        "Usuarios principales: administradores financieros, contadores y jefes de RRHH que necesitan "
        "gestionar planillas de personal y registros contables según la normativa SUNAT."
    )
    doc.add_paragraph("Historias de usuario iniciales:")
    for story in [
        "Como contador, quiero registrar comprobantes de compra y venta para generar automáticamente "
        "el Libro de Compras y Libro de Ventas conforme a la normativa SUNAT.",
        "Como administrador de RRHH, quiero calcular automáticamente los sueldos y descuentos del "
        "personal para generar el reporte de planilla mensual en formato PDF.",
        "Como gerente financiero, quiero visualizar los reportes de balance y estado de resultados "
        "para apoyar la toma de decisiones empresariales.",
    ]:
        body(doc, story, indent=True)

    h2(doc, "Modelo de Sistema")
    body(doc, "Identificación de entradas, procesos y salidas del módulo financiero.")
    body(doc, "Representación en diagrama de bloques sistémico (Input → Procesamiento → Output).")
    body(doc, "Ejemplo: Datos de empleado → Cálculo AFP/ONP + CTS + vacaciones → Reporte de planilla registrado en BD.")

    h2(doc, "Variables del Sistema")
    body(doc, "Variables de estado: número de empleados activos, total de planilla mensual, saldo contable.")
    body(doc, "Variables de control: porcentajes AFP/ONP (10 %/13 %), tasa IGV (18 %), tasas de renta.")
    body(doc, "Variables de salida: reportes de planilla, Libro de Compras, Libro de Ventas, balances financieros.")

    h2(doc, "Relaciones Causales")
    body(doc, "Diagramas de causalidad que muestran cómo las variables se influyen mutuamente.")
    body(doc, "Ejemplo: Mayor número de empleados → Mayor tiempo de cálculo → Mayor carga en PostgreSQL.")
    body(doc, "Ejemplo: Datos tributarios actualizados → Cálculo correcto de IGV → Cumplimiento SUNAT.")

    h2(doc, "Retroalimentación")
    body(doc, "Identificación de bucles de retroalimentación:")
    body(doc, "Positivo: más transacciones registradas → más historial contable → mejores reportes financieros.")
    body(doc, "Negativo: errores en datos tributarios → reportes incorrectos → mayor tiempo de corrección → menor productividad.")

    h2(doc, "Modelo Dinámico Simplificado")
    body(doc, "Stock: total de registros de empleados y transacciones contables acumuladas.")
    body(doc, "Flujos: tasa de ingreso de nuevos empleados y registro de transacciones por período.")
    body(doc, "Feedback: capacidad del sistema para procesar nóminas y reportes tributarios en tiempo real.")

    h2(doc, "Indicadores de Desempeño")
    body(doc, "Tiempo de cálculo de planilla mensual para 100 empleados (objetivo: < 30 segundos).")
    body(doc, "Número de reportes SUNAT generados correctamente vs. con errores de validación.")
    body(doc, "Nivel de satisfacción del usuario con la interfaz del módulo financiero.")
    doc.add_page_break()

    # ── PLANIFICACIÓN – SPRINT 0 ───────────────────────────────
    h1(doc, "Planificación – Sprint 0")
    h2(doc, "Roles del equipo Scrum")
    for role, person in [
        ("Product Owner",              "Docente del Curso – M.Sc. Juan Carlos Pinto Larico."),
        ("Sprint",                     "Alvis Danival Quispe Huayta – Analista de Requisitos."),
        ("Frontend",                   "Luis Fernando Cutiri Vilca – Diseñador de Interfaz de Usuario."),
        ("Backend",                    "Elias Ronald Ticona Callata – Desarrollador de Lógica de Aplicación."),
        ("Arquitecto y Admin. DB",     "Edison David Supo Cruz – Encargado de elaborar el diagrama de clases y esquema de BD."),
    ]:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(1.5)
        rl = p.add_run(role)
        rl.bold = True; rl.font.color.rgb = LBLUE; rl.font.size = Pt(11)
        p.add_run(f"\n{person}").font.size = Pt(11)

    h2(doc, "Backlog inicial del producto")
    for item in [
        "Registro y gestión de datos de empleados (nombre, cargo, salario base).",
        "Cálculo automático de planilla con AFP, ONP, CTS y gratificaciones.",
        "Generación de reportes de pago mensuales en formato PDF.",
        "Registro de comprobantes de compra y venta con datos SUNAT.",
        "Generación automática del Libro de Compras y Libro de Ventas.",
        "Integración de tasas tributarias SUNAT (IGV 18 %, renta de 5.ª categoría).",
        "Generación de reportes financieros: balance general y estado de resultados.",
        "Autenticación de usuarios con control de acceso por roles.",
        "Exportación de reportes a formatos PDF y Excel.",
    ]:
        bullet(doc, item)
    doc.add_page_break()

    # ── ANÁLISIS DE REQUISITOS ─────────────────────────────────
    h1(doc, "Análisis de Requisitos")
    h2(doc, "Requisitos funcionales")
    make_table(doc,
        ["ID", "Nombre del Requisito", "Requisito Funcional Redactado"],
        [
            ("RF-001", "Gestión de Empleados",
             "El sistema debe permitir registrar, editar y gestionar los datos del personal "
             "para el administrador de RRHH con el fin de mantener actualizada la nómina."),
            ("RF-002", "Cálculo de Planillas",
             "El sistema debe permitir calcular automáticamente sueldos, AFP, ONP y CTS "
             "para el módulo de planillas con el fin de generar la planilla mensual en forma precisa."),
            ("RF-003", "Reporte de Pago",
             "El sistema debe permitir generar reportes de pago en PDF para el administrador "
             "financiero con el fin de documentar los pagos realizados al personal."),
            ("RF-004", "Registro Contable",
             "El sistema debe permitir registrar comprobantes de compra y venta para el contador "
             "con el fin de mantener el registro tributario actualizado."),
            ("RF-005", "Libro de Compras y Ventas",
             "El sistema debe permitir generar el Libro de Compras y Libro de Ventas según formato "
             "SUNAT para el contador con el fin de cumplir las obligaciones tributarias."),
            ("RF-006", "Normativa Tributaria",
             "El sistema debe aplicar automáticamente la normativa tributaria vigente (IGV 18 %, "
             "renta) para el módulo contable con el fin de garantizar el cumplimiento fiscal."),
            ("RF-007", "Reportes Financieros",
             "El sistema debe generar reportes de balance general y estado de resultados para la "
             "gerencia con el fin de apoyar la toma de decisiones empresariales."),
            ("RF-008", "Autenticación",
             "El sistema debe autenticar usuarios mediante credenciales seguras para el administrador "
             "con el fin de controlar el acceso a información financiera sensible."),
        ],
        col_widths_cm=[2.2, 4.0, 10.0]
    )
    doc.add_paragraph()
    h2(doc, "Requisitos no funcionales")
    make_table(doc,
        ["ID", "Categoría", "Criterio Medible", "Requisito No Funcional Redactado"],
        [
            ("RNF-001","Rendimiento",
             "Cálculo planilla < 30 s / 100 empleados",
             "El sistema debe calcular la planilla de 100 empleados con tiempo de respuesta ≤ 30 s."),
            ("RNF-002","Seguridad",
             "Cifrado AES-256, roles de acceso",
             "El sistema debe cifrar credenciales y datos financieros con AES-256 y gestión de roles."),
            ("RNF-003","Usabilidad",
             "Tareas frecuentes en ≤ 3 clics",
             "La interfaz debe permitir completar tareas frecuentes en no más de 3 interacciones."),
            ("RNF-004","Compatibilidad",
             "Windows 10+, .NET Framework 4.8 / .NET Core",
             "El sistema debe operar en Windows 10+ con .NET Framework 4.8 o .NET Core instalado."),
            ("RNF-005","Mantenibilidad",
             "Módulos independientes y código documentado",
             "La arquitectura modular debe permitir actualizar un módulo sin afectar los demás."),
        ],
        col_widths_cm=[2.2, 3.0, 4.5, 6.5]
    )
    doc.add_page_break()

    # ── DIAGRAMAS UML ──────────────────────────────────────────
    h1(doc, "Diagramas UML")

    h2(doc, "Diagrama de Casos de Uso")
    body(doc, "Actores: Administrador RRHH, Contador, Gerente Financiero, Sistema.")
    body(doc, "Casos de uso identificados:")
    for cu in [
        "Registrar empleado",
        "Calcular planilla mensual",
        "Generar reporte de pago (PDF)",
        "Registrar comprobante de compra / venta",
        "Generar Libro de Compras y Libro de Ventas",
        "Aplicar normativa tributaria SUNAT",
        "Generar reporte financiero y balance",
        "Autenticar usuario",
    ]:
        bullet(doc, cu)
    italic_note(doc, "Figura 1: Diagrama de Casos de Uso – elaborar en Visual Paradigm (https://online.visual-paradigm.com/)")

    h2(doc, "Diagrama de Clases")
    body(doc, "Clases principales del módulo Gestión Financiera y Contable:")
    for cls in [
        "Empleado: id:int, nombre:String, cargo:String, salarioBase:Decimal; "
        "calcularSueldo(), calcularDescuentos(), obtenerBeneficios().",
        "Planilla: id:int, periodo:String, totalBruto:Decimal, totalDescuentos:Decimal, totalNeto:Decimal; "
        "generar(), exportarPDF(), guardar().",
        "DetallePlanilla: idEmpleado:int, sueldo:Decimal, afp:Decimal, onp:Decimal, cts:Decimal; calcular().",
        "Comprobante: id:int, tipo:String, fecha:Date, ruc:String, monto:Decimal, igv:Decimal; "
        "registrar(), validar().",
        "LibroContable: id:int, tipo:String, periodo:String; generar(), exportar(), validarSUNAT().",
        "ReporteFinanciero: id:int, tipo:String, fecha:Date; generar(), exportarPDF().",
        "Usuario: id:int, username:String, passwordHash:String, rol:String; login(), logout(), verificarPermiso().",
        "BaseDatos: conexion:String; ejecutarConsulta(), guardarRegistro(), iniciarTransaccion().",
    ]:
        body(doc, cls, indent=True)
    italic_note(doc, "Figura 2: Diagrama de Clases – elaborar en Visual Paradigm")

    h2(doc, "Diagrama de Secuencia")
    italic_note(doc, "Figura 3: Cálculo de Planilla Mensual")
    for i, paso in enumerate([
        "Administrador RRHH selecciona el período en la interfaz.",
        "Interfaz envía solicitud de cálculo al módulo Planilla.",
        "Planilla consulta la lista de empleados activos en BaseDatos.",
        "BaseDatos retorna empleados con salarios base y configuración de descuentos.",
        "Planilla ejecuta el cálculo de sueldos, AFP/ONP, CTS y gratificaciones.",
        "Planilla guarda los resultados en BaseDatos (tabla DetallePlanilla).",
        "Interfaz muestra el reporte de planilla y opciones de exportación.",
    ], 1):
        p = doc.add_paragraph(f"{i}. {paso}")
        p.paragraph_format.left_indent = Cm(1.5)
    italic_note(doc, "Figura 3: Diagrama de Secuencia – elaborar en Visual Paradigm")

    h2(doc, "Clase Base Datos")
    body(doc,
        "Atributos: conexion:String, esquema:String; "
        "Métodos: ejecutarConsulta(), guardarRegistro(), iniciarTransaccion(), confirmarTransaccion(), revertirTransaccion().",
        indent=True
    )

    h2(doc, "Diagrama Entidad Relaciones")
    for rel in [
        "Empleado (1) → (N) Planilla: un empleado tiene múltiples registros de planilla.",
        "Planilla (1) → (N) DetallePlanilla: cada planilla contiene detalles de pago por empleado.",
        "Comprobante (N) → (1) LibroContable: múltiples comprobantes pertenecen a un libro por período.",
        "Usuario (N) ↔ (M) Rol: los usuarios tienen roles que determinan sus permisos.",
    ]:
        body(doc, rel, indent=True)
    italic_note(doc, "Figura 4: Diagrama Entidad-Relaciones – elaborar en Visual Paradigm")

    h2(doc, "Diagrama de Objetos")
    for obj in [
        'emp001 : Empleado → nombre = "María López", cargo = "Contadora", salarioBase = 2 800.00',
        'plan2026_05 : Planilla → periodo = "Mayo 2026", totalBruto = 2 800.00, totalDescuentos = 364.00, totalNeto = 2 436.00',
        'comp001 : Comprobante → tipo = "Factura", ruc = "20123456789", monto = 1 180.00, igv = 180.00',
        'Relación: emp001 → plan2026_05 (tiene planilla en Mayo 2026)',
        'Relación: comp001 → libro2026_05: LibroVentas (registrado en Libro de Ventas Mayo 2026)',
    ]:
        body(doc, obj, indent=True)
    italic_note(doc, "Figura 5: Diagrama de Objetos – elaborar en Visual Paradigm")
    doc.add_page_break()

    # ── REFERENCIAS ────────────────────────────────────────────
    h1(doc, "Referencias")
    for ref in [
        "SUNAT. (2026). Normativa tributaria peruana – Libros Contables Electrónicos. Lima, Perú: SUNAT.",
        "Schwaber, K., & Sutherland, J. (2020). La Guía Scrum: Las reglas del juego. Scrum.org.",
        "Microsoft. (2024). C# programming guide (.NET documentation). Microsoft Learn.",
        "PostgreSQL Global Development Group. (2024). PostgreSQL 16 Documentation.",
        "Pressman, R. S., & Maxim, B. R. (2015). Ingeniería del software: Un enfoque práctico (8.ª ed.). McGraw-Hill.",
    ]:
        p = doc.add_paragraph(ref)
        p.paragraph_format.left_indent   = Cm(1.0)
        p.paragraph_format.first_line_indent = Cm(-1.0)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    doc.add_page_break()

    # ── ENTREGABLES DEL SPRINT 0 ───────────────────────────────
    h1(doc, "Entregables del Sprint 0")
    for i, e in enumerate([
        "Hoja de Identificación del Proyecto.",
        "Hoja de Diseño Técnico.",
        "Identificación de Requisitos Funcionales.",
        "Definición de Requisitos No Funcionales.",
        "Documento con visión del producto – se detalla el funcionamiento del aplicativo con imágenes y capturas de pantallas.",
    ], 1):
        p = doc.add_paragraph(f"{i})  {e}")
        p.paragraph_format.left_indent = Cm(1.5)
    doc.add_page_break()

    # ── ANEXO 1 ────────────────────────────────────────────────
    h1(doc, "Anexo 1: Hoja de Identificación del Proyecto")
    doc.add_paragraph()
    make_table(doc,
        ["Campo", "Valor"],
        [
            ("Nombre del Proyecto:", "Sistema ERP – Módulo de Gestión Financiera y Contable"),
            ("Código del Proyecto:", "ERP-GFC-001-2026"),
            ("Líder de Proyecto:",   "Alvis Danival Quispe Huayta"),
            ("Fecha de Creación:",   "23 de mayo de 2026"),
            ("Versión:",             "1.0.0.0"),
        ],
        col_widths_cm=[5.0, 11.0]
    )
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run("2. Matriz de Requisitos Funcionales: ").bold = True
    p.add_run("Esta tabla permite una visión global y rápida de las funcionalidades identificadas.")
    make_table(doc,
        ["ID", "Nombre del Requisito", "Descripción Breve", "Prioridad"],
        [
            ("RF-001","Gestión de Empleados","Registrar, editar y consultar datos del personal.","Alta"),
            ("RF-002","Cálculo de Planillas","Cálculo automático de sueldos, AFP, ONP, CTS.","Alta"),
            ("RF-003","Reporte de Pago","Exportar boletas de pago en PDF.","Alta"),
            ("RF-004","Registro Contable","Registrar comprobantes de compra y venta.","Alta"),
            ("RF-005","Libros SUNAT","Generar Libro de Compras y Libro de Ventas.","Alta"),
            ("RF-006","Normativa Tributaria","Aplicar tasas IGV y renta vigentes según SUNAT.","Alta"),
            ("RF-007","Reportes Financieros","Generar balance general y estado de resultados.","Media"),
            ("RF-008","Autenticación","Login con credenciales y control de acceso por roles.","Alta"),
        ],
        col_widths_cm=[2.2, 4.0, 6.8, 2.0]
    )
    doc.add_page_break()

    # ── ANEXO 2 ────────────────────────────────────────────────
    h1(doc, "Anexo 2: Hoja de Diseño Técnico")
    p = doc.add_paragraph()
    for label, val in [("Proyecto: ","Sistema ERP – Módulo de Gestión Financiera y Contable  "),
                       ("Tecnologías: ","C#, PostgreSQL, PDO  "),
                       ("Metodología: ","Ágil – Scrum  "),
                       ("Versión: ","1.0  "),
                       ("Autor: ","Equipo de desarrollo – UNAJ  "),
                       ("Fecha: ","Mayo 2026")]:
        rl = p.add_run(label); rl.bold = True
        p.add_run(val)

    for n, title, items in [
        (1, "Introducción", [
            "Este documento describe el diseño técnico del Sistema ERP – Módulo de Gestión Financiera "
            "y Contable, incluyendo arquitectura, componentes y diagramas de interacción. El objetivo "
            "es garantizar una implementación modular, escalable y mantenible que cumpla los requisitos "
            "del negocio y la normativa SUNAT."
        ]),
        (2, "Arquitectura del Sistema", []),
        (3, "Componentes Principales", []),
        (4, "Diagrama de Interacción (Secuencia)", []),
        (5, "Consideraciones Técnicas", []),
        (6, "Criterios de Aceptación", []),
    ]:
        p = doc.add_paragraph()
        p.add_run(f"{n}. {title}").bold = True
        for it in items:
            body(doc, it)

    # Arquitectura detallada
    for layer, subitems in [
        ("Capa de Presentación (UI):", [
            "Interfaz gráfica en C# (Windows Forms / WPF).",
            "Formularios: gestión de empleados, registro contable, visualización de reportes.",
        ]),
        ("Capa de Lógica de Negocio:", [
            "Módulo Planillas: cálculo automático de sueldos, AFP, ONP, CTS.",
            "Módulo Contable SUNAT: aplicación de normativa y generación de libros.",
            "Módulo Reportes: generación de balances y estados financieros.",
        ]),
        ("Capa de Datos:", [
            "Base de datos PostgreSQL.",
            "Tablas: Empleados, Planillas, DetallePlanilla, Comprobantes, LibrosContables, Usuarios.",
            "Procedimientos almacenados PL/pgSQL para cálculo de planillas y reportes.",
        ]),
    ]:
        p = doc.add_paragraph(f"• {layer}")
        p.paragraph_format.left_indent = Cm(0.5)
        p.runs[0].bold = True
        for sub in subitems:
            ps = doc.add_paragraph(f"○ {sub}")
            ps.paragraph_format.left_indent = Cm(1.5)

    for comp, desc in [
        ("Componente Empleado:","gestiona el registro y consulta de datos del personal activo."),
        ("Componente Planilla:","ejecuta el cálculo automático de sueldos y descuentos con PL/pgSQL."),
        ("Componente ContabilidadSUNAT:","administra comprobantes y genera libros contables."),
        ("Componente Reporte:","genera y exporta reportes financieros en PDF y Excel."),
        ("Componente BaseDatos:","gestiona la conexión segura y consultas a PostgreSQL mediante PDO."),
        ("Componente Interfaz:","presenta formularios, opciones y resultados al usuario final."),
    ]:
        p = doc.add_paragraph(f"• {comp} ")
        p.paragraph_format.left_indent = Cm(0.5)
        p.runs[0].bold = True
        p.add_run(desc)

    p = doc.add_paragraph("Escenario: Generación del Libro de Ventas Mensual")
    p.runs[0].bold = True
    for i, paso in enumerate([
        "Contador selecciona el período en la interfaz de gestión contable.",
        "Interfaz solicita al módulo ContabilidadSUNAT la generación del Libro de Ventas.",
        "ContabilidadSUNAT consulta comprobantes de venta del período en BaseDatos.",
        "BaseDatos retorna comprobantes con montos e IGV.",
        "ContabilidadSUNAT valida los comprobantes contra la normativa SUNAT.",
        "ContabilidadSUNAT estructura el Libro de Ventas y lo guarda en BaseDatos.",
        "Interfaz muestra el Libro de Ventas y ofrece exportación al Contador.",
    ], 1):
        doc.add_paragraph(f"{i}. {paso}").paragraph_format.left_indent = Cm(1.5)

    for tech, desc in [
        ("Lenguaje:","C# (.NET Core)."),
        ("Integración PostgreSQL:","acceso mediante PDO con SSL y procedimientos almacenados PL/pgSQL."),
        ("Normativa SUNAT:","tablas de configuración con tasas IGV, renta y formatos de libros electrónicos."),
        ("Patrones de diseño:","MVC, Singleton (conexión BD), Repository (abstracción de datos)."),
    ]:
        p = doc.add_paragraph(f"• {tech} ")
        p.paragraph_format.left_indent = Cm(0.5)
        p.runs[0].bold = True
        p.add_run(desc)

    for crit in [
        "La arquitectura debe permitir agregar nuevos módulos sin modificar la lógica del módulo financiero.",
        "Cada operación contable debe registrarse con trazabilidad completa (usuario, fecha, comprobante, resultado).",
        "El Libro de Compras y Ventas debe cumplir el formato vigente SUNAT para libros electrónicos.",
        "El cálculo de planillas debe ser verificable con tolerancia de ± S/ 0.01.",
    ]:
        doc.add_paragraph(f"• {crit}").paragraph_format.left_indent = Cm(0.5)
    doc.add_page_break()

    # ── ANEXO 3 ────────────────────────────────────────────────
    h1(doc, "Anexo 3: Identificación de Requisitos Funcionales")
    doc.add_paragraph()
    doc.add_paragraph().add_run("Instrumento 1: Identificación de Requisitos Funcionales").bold = True
    doc.add_paragraph().add_run("Contexto del sistema").bold = True
    bullet(doc, "Nombre del sistema: SISTEMA ERP – MÓDULO DE GESTIÓN FINANCIERA Y CONTABLE  (C# – PostgreSQL – PDO – PL/pgSQL)")
    bullet(doc, "Breve descripción: Módulo ERP para gestión automatizada de planillas de personal y contabilidad SUNAT.")

    doc.add_paragraph().add_run("Pasos de trabajo").bold = True
    for n, title, subs in [
        (1, "Identificar actores principales", [
            "¿Quiénes usarán el sistema? → Administrador RRHH, Contador, Gerente Financiero, Administrador del Sistema.",
            "¿Qué roles tienen? → RRHH gestiona empleados y planillas; Contador gestiona comprobantes y libros; Gerente visualiza reportes.",
        ]),
        (2, "Definir funciones esperadas", [
            "¿Qué tareas debe permitir? → Registrar empleados, calcular planillas, registrar comprobantes, generar libros SUNAT.",
            "¿Qué entradas/salidas? → Entrada: datos de empleados y comprobantes. Salida: planillas PDF, libros contables, balances.",
        ]),
        (3, "Redactar requisitos funcionales", [
            'Formato: "El sistema debe permitir [acción] para [actor] con el fin de [objetivo]."',
        ]),
    ]:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.5)
        p.add_run(f"{n}. {title}").bold = True
        for sub in subs:
            ps = doc.add_paragraph(f"   ○ {sub}")
            ps.paragraph_format.left_indent = Cm(1.5)

    doc.add_paragraph().add_run("Tabla de registro").bold = True
    make_table(doc,
        ["Nº", "Actor", "Acción esperada", "Requisito funcional redactado"],
        [
            ("1","Administrador RRHH","Registrar datos de empleados",
             "El sistema debe permitir registrar, editar y consultar datos del personal para el Administrador RRHH con el fin de mantener actualizada la nómina."),
            ("2","Administrador RRHH","Calcular planilla mensual",
             "El sistema debe permitir calcular automáticamente sueldos, AFP y ONP para el Administrador RRHH con el fin de generar la planilla mensual precisa."),
            ("3","Administrador RRHH","Generar reporte de pago",
             "El sistema debe permitir generar boletas de pago en PDF para el Administrador RRHH con el fin de documentar los pagos del personal."),
            ("4","Contador","Registrar comprobantes",
             "El sistema debe permitir registrar comprobantes de compra y venta para el Contador con el fin de mantener el registro contable actualizado."),
            ("5","Contador","Generar libros SUNAT",
             "El sistema debe permitir generar el Libro de Compras y Ventas para el Contador con el fin de cumplir las obligaciones tributarias ante la SUNAT."),
            ("6","Gerente Financiero","Visualizar reportes",
             "El sistema debe permitir generar balance general y estado de resultados para el Gerente con el fin de apoyar la toma de decisiones."),
            ("7","Administrador del Sistema","Gestionar accesos",
             "El sistema debe permitir crear y modificar cuentas con roles para el Administrador con el fin de controlar el acceso al sistema."),
        ],
        col_widths_cm=[1.0, 3.5, 4.0, 7.5]
    )
    doc.add_page_break()

    # ── ANEXO 4 ────────────────────────────────────────────────
    h1(doc, "Anexo 4: Definición de Requisitos No Funcionales")
    doc.add_paragraph()
    doc.add_paragraph().add_run("Instrumento 2: Definición de Requisitos No Funcionales").bold = True
    doc.add_paragraph().add_run("Contexto del sistema").bold = True
    bullet(doc, "Nombre del sistema: SISTEMA ERP – MÓDULO DE GESTIÓN FINANCIERA Y CONTABLE  (T. FORM 1 280×720)")
    bullet(doc, "Breve descripción: Sistema de escritorio en C# para gestión de planillas y contabilidad SUNAT.")

    doc.add_paragraph().add_run("Categorías sugeridas").bold = True
    for i, cat in enumerate([
        "Rendimiento (tiempo de respuesta, capacidad de usuarios concurrentes).",
        "Seguridad (autenticación, cifrado, control de acceso).",
        "Usabilidad (facilidad de uso, accesibilidad, interfaz amigable).",
        "Compatibilidad (sistemas operativos, versiones de .NET).",
        "Mantenibilidad (facilidad de actualización, documentación).",
    ], 1):
        doc.add_paragraph(f"{i}. {cat}").paragraph_format.left_indent = Cm(0.5)

    doc.add_paragraph().add_run("Pasos de trabajo").bold = True
    for i, paso in enumerate([
        "Seleccionar categorías relevantes para el sistema financiero.",
        'Definir criterios medibles (ejemplo: "cálculo de planilla < 30 s para 100 empleados").',
        'Redactar: "El sistema debe [característica] con un nivel de [criterio medible]."',
    ], 1):
        doc.add_paragraph(f"{i}. {paso}").paragraph_format.left_indent = Cm(0.5)

    doc.add_paragraph().add_run("Tabla de registro").bold = True
    make_table(doc,
        ["Nº", "Categoría", "Criterio Medible", "Requisito No Funcional Redactado"],
        [
            ("1","Rendimiento","Planilla ≤ 30 s / 100 empleados",
             "El sistema debe calcular la planilla de 100 empleados con un nivel de respuesta máximo de 30 segundos."),
            ("2","Seguridad","Cifrado AES-256, roles de acceso",
             "El sistema debe proteger credenciales y datos financieros con un nivel de cifrado AES-256 y control por roles."),
            ("3","Usabilidad","Tareas frecuentes en ≤ 3 clics",
             "La interfaz debe ser intuitiva con un nivel de usabilidad que permita completar tareas frecuentes en máximo 3 interacciones."),
            ("4","Compatibilidad","Windows 10+, .NET 4.8 / .NET Core",
             "El sistema debe operar en Windows 10 y superiores con un nivel de compatibilidad que incluya .NET Framework 4.8."),
            ("5","Mantenibilidad","Módulos independientes y documentados",
             "La arquitectura debe ser modular con un nivel de mantenibilidad que permita actualizar un módulo sin afectar los demás."),
        ],
        col_widths_cm=[1.0, 3.0, 4.5, 7.5]
    )
    doc.add_page_break()

    # ── ANEXO 5 ────────────────────────────────────────────────
    h1(doc, "Anexo 5: Documento con visión del producto")
    doc.add_paragraph()
    body(doc,
        "En esta sección se detalla el funcionamiento del aplicativo mediante imágenes y capturas de "
        "pantalla del Sistema ERP – Módulo de Gestión Financiera y Contable, incluyendo los principales "
        "formularios y flujos de trabajo."
    )
    body(doc,
        "[Nota: Las capturas de pantalla y mockups de la interfaz serán incorporados durante el desarrollo "
        "del Sprint 1. Para el Sprint 0 se presentan los wireframes de baja fidelidad de los módulos principales.]"
    )
    for section_title, items in [
        ("Módulo de Planillas – Wireframes:", [
            "Formulario de registro de empleados: nombre, cargo, DNI, salario base, AFP/ONP, fecha de ingreso.",
            "Pantalla de cálculo de planilla con tabla de resultados por empleado (bruto, descuentos, neto).",
            "Vista de reporte de pago con totales y opción de exportación a PDF.",
        ]),
        ("Módulo Contable SUNAT – Wireframes:", [
            "Formulario de registro de comprobantes con validación de RUC y cálculo automático de IGV.",
            "Vista del Libro de Compras con filtro por período, totales de base imponible e IGV.",
            "Vista del Libro de Ventas con validación de formato SUNAT.",
            "Panel de reportes financieros: balance general y estado de resultados por período.",
        ]),
    ]:
        p = doc.add_paragraph()
        p.add_run(section_title).bold = True
        p.runs[0].font.color.rgb = LBLUE
        for it in items:
            bullet(doc, it)

    # ── GUARDAR ────────────────────────────────────────────────
    out = os.path.join(OUT_DIR, "Entregable_1_ERP_GestionFinanciera.docx")
    doc.save(out)
    print(f"[OK] DOCX guardado: {out}")
    return out


# ─────────────────────────────────────────────────────────────
#  GENERAR PDF con WeasyPrint
# ─────────────────────────────────────────────────────────────
def img_b64(path):
    if os.path.exists(path):
        with open(path, "rb") as f:
            data = base64.b64encode(f.read()).decode()
        ext = "jpeg" if path.endswith(".jpeg") else "png"
        return f"data:image/{ext};base64,{data}"
    return ""

def build_pdf():
    unaj_b64 = img_b64(UNAJ_IMG)
    sist_b64 = img_b64(SIST_IMG)
    logo_html = ""
    if unaj_b64:
        logo_html += f'<img src="{unaj_b64}" style="height:60px;margin-right:10px;">'
    if sist_b64:
        logo_html += f'<img src="{sist_b64}" style="height:60px;">'

    HTML_CONTENT = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8">
<style>
@font-face {{font-family:Calibri;src:local('Calibri'),local('Arial');}}
* {{box-sizing:border-box;margin:0;padding:0;}}
body {{font-family:Calibri,Arial,sans-serif;font-size:11pt;color:#222;line-height:1.5;}}

/* ── PORTADA ── */
.cover {{
  page:cover;
  width:100%;min-height:100vh;
  display:flex;flex-direction:column;
}}
.cover-banner {{
  background:linear-gradient(135deg,#1F5C99 60%,#2E74B5 100%);
  height:120px;width:100%;
}}
.cover-body {{
  flex:1;display:flex;flex-direction:column;
  align-items:center;justify-content:center;
  padding:40px 60px;
}}
.cover-title {{
  font-size:22pt;font-weight:bold;color:#1F5C99;
  text-align:center;line-height:1.3;margin-bottom:16px;
}}
.cover-subtitle {{
  font-size:10pt;color:#555;text-align:center;
  max-width:520px;margin-bottom:60px;
}}
.cover-info {{
  align-self:flex-end;text-align:right;font-size:10pt;
  border-left:3px solid #1F5C99;padding-left:14px;
}}
.cover-info .lbl {{color:#1F5C99;font-weight:bold;display:block;margin-bottom:4px;}}

/* ── PÁGINAS NORMALES ── */
@page {{size:letter;margin:2.54cm 2.54cm 2.54cm 3cm;}}
@page cover {{size:letter;margin:0;}}

/* Encabezado / pie se insertan en cada sección con HTML */
.page-header {{
  border-bottom:1.5px solid #000;
  padding-bottom:4px;margin-bottom:16px;
  font-size:8pt;font-weight:bold;line-height:1.4;
}}
.page-footer {{
  border-top:1.5px solid #000;
  padding-top:4px;margin-top:16px;
  font-size:8pt;line-height:1.4;
  display:flex;justify-content:space-between;
}}

/* ── TIPOGRAFÍA ── */
h1 {{font-size:14pt;color:#1F5C99;margin:18px 0 8px;}}
h2 {{font-size:12pt;color:#2E74B5;margin:14px 0 6px;}}
p  {{text-align:justify;margin-bottom:8px;}}
ul {{margin-left:28px;margin-bottom:8px;}}
li {{margin-bottom:4px;text-align:justify;}}
.indent {{padding-left:28px;}}
.italic-note {{font-style:italic;font-size:9pt;color:#666;padding-left:28px;margin-bottom:8px;}}
.page-break {{page-break-after:always;}}

/* ── TABLAS ── */
table {{width:100%;border-collapse:collapse;margin-bottom:12px;font-size:9pt;}}
th,td {{border:1px solid #999;padding:4px 6px;vertical-align:top;}}
th {{background:#D9E2F3;font-weight:bold;text-align:center;}}

/* ── CUADRO INFO PORTADA ── */
.info-box {{border-left:3px solid #1F5C99;padding-left:14px;text-align:right;}}
.info-box b {{color:#1F5C99;}}
</style></head><body>

<!-- ══════════════ PORTADA ══════════════ -->
<div class="cover">
  <div class="cover-banner"></div>
  <div class="cover-body">
    {('<div style="margin-bottom:20px;">'+logo_html+'</div>') if logo_html else ''}
    <div class="cover-title">
      ENTREGABLE 1:<br>DOCUMENTACIÓN INICIAL DEL PROYECTO DE SOFTWARE –<br>SPRINT 0 Y ANÁLISIS TÉCNICO
    </div>
    <div class="cover-subtitle">
      APLICACIÓN DE INGENIERÍA DE SOFTWARE EN EL DESARROLLO DEL<br>
      SISTEMA ERP – MÓDULO DE GESTIÓN FINANCIERA Y CONTABLE<br>
      UTILIZANDO SCRUM PARA EL CURSO TALLER DE PROCESOS ERP
    </div>
    <div class="info-box">
      <b>Descripción breve</b><br>
      Curso: Taller de Procesos ERP<br>
      Ciclo académico: 2026-I<br>
      Integrantes del equipo Sprint:<br>
      1. Alvis Danival Quispe Huayta<br>
      2. Elias Ronald Ticona Callata<br>
      3. Luis Fernando Cutiri Vilca<br>
      4. Edison David Supo Cruz<br><br>
      Fecha: 2026-1<br><br>
      M.Sc. Juan Carlos Pinto Larico<br>
      Docente
    </div>
  </div>
</div>

<!-- ══ Función reutilizable: encabezado + contenido + pie ══ -->
<!-- En weasyprint no hay running elements fácil; usamos header/footer manual por sección -->

<div class="page-break"></div>

<!-- ══════════════ RESUMEN ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Resumen</h1>
<p>El presente documento constituye el Entregable 1 del proyecto ERP desarrollado en el curso
Taller de Procesos ERP de la Escuela Profesional de Ingeniería de Software y Sistemas de la
Universidad Nacional de Juliaca. El proyecto consiste en el diseño e implementación del Módulo
de Gestión Financiera y Contable de un sistema ERP modular, aplicando la metodología ágil Scrum.</p>
<p>El módulo abarca dos subsistemas: el Sistema de Planillas, para el cálculo automático de
sueldos, beneficios y descuentos, y la generación de reportes de pago; y el Sistema Contable
SUNAT con el Libro de Compras, Libro de Ventas, integración con la normativa tributaria y
generación de reportes financieros y balances contables.</p>
<p>El equipo está conformado por cuatro integrantes: Alvis Danival Quispe Huayta (Sprint –
Analista de Requisitos), Elias Ronald Ticona Callata (Backend – Desarrollador de Lógica de
Aplicación), Luis Fernando Cutiri Vilca (Frontend – Diseñador de Interfaz de Usuario) y Edison
David Supo Cruz (Arquitecto y Administrador de Base de Datos). El sistema será desarrollado
en C# con PostgreSQL bajo arquitectura de capas.</p>
<p>Este documento presenta la planificación del Sprint 0 con la identificación de requisitos
funcionales y no funcionales, los diagramas UML por rol, el backlog inicial del producto y los
anexos técnicos requeridos para el inicio del desarrollo del módulo financiero.</p>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 1</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ TABLA DE CONTENIDO ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Contenido</h1>
<table style="border:none;font-size:10pt;">
<tr><td style="border:none;color:#1F5C99;">Resumen</td><td style="border:none;text-align:right;color:#1F5C99;">1</td></tr>
<tr><td style="border:none;color:#1F5C99;">Introducción</td><td style="border:none;text-align:right;color:#1F5C99;">2</td></tr>
<tr><td style="border:none;color:#1F5C99;">Objetivo</td><td style="border:none;text-align:right;color:#1F5C99;">3</td></tr>
<tr><td style="border:none;padding-left:20px;">Objetivo general</td><td style="border:none;text-align:right;">3</td></tr>
<tr><td style="border:none;padding-left:20px;">Objetivos específicos</td><td style="border:none;text-align:right;">3</td></tr>
<tr><td style="border:none;color:#1F5C99;">Visión del Producto</td><td style="border:none;text-align:right;color:#1F5C99;">4</td></tr>
<tr><td style="border:none;padding-left:20px;">Modelo de Sistema</td><td style="border:none;text-align:right;">4</td></tr>
<tr><td style="border:none;padding-left:20px;">Variables del Sistema</td><td style="border:none;text-align:right;">4</td></tr>
<tr><td style="border:none;padding-left:20px;">Relaciones Causales</td><td style="border:none;text-align:right;">4</td></tr>
<tr><td style="border:none;padding-left:20px;">Retroalimentación</td><td style="border:none;text-align:right;">5</td></tr>
<tr><td style="border:none;padding-left:20px;">Modelo Dinámico Simplificado</td><td style="border:none;text-align:right;">5</td></tr>
<tr><td style="border:none;padding-left:20px;">Indicadores de Desempeño</td><td style="border:none;text-align:right;">5</td></tr>
<tr><td style="border:none;color:#1F5C99;">Planificación – Sprint 0</td><td style="border:none;text-align:right;color:#1F5C99;">6</td></tr>
<tr><td style="border:none;padding-left:20px;">Roles del equipo Scrum</td><td style="border:none;text-align:right;">6</td></tr>
<tr><td style="border:none;padding-left:20px;">Backlog inicial del producto</td><td style="border:none;text-align:right;">6</td></tr>
<tr><td style="border:none;color:#1F5C99;">Análisis de Requisitos</td><td style="border:none;text-align:right;color:#1F5C99;">7</td></tr>
<tr><td style="border:none;padding-left:20px;">Requisitos funcionales</td><td style="border:none;text-align:right;">7</td></tr>
<tr><td style="border:none;padding-left:20px;">Requisitos no funcionales</td><td style="border:none;text-align:right;">8</td></tr>
<tr><td style="border:none;color:#1F5C99;">Diagramas UML</td><td style="border:none;text-align:right;color:#1F5C99;">9</td></tr>
<tr><td style="border:none;padding-left:20px;">Diagrama de Casos de Uso</td><td style="border:none;text-align:right;">9</td></tr>
<tr><td style="border:none;padding-left:20px;">Diagrama de Clases</td><td style="border:none;text-align:right;">9</td></tr>
<tr><td style="border:none;padding-left:20px;">Diagrama de Secuencia</td><td style="border:none;text-align:right;">10</td></tr>
<tr><td style="border:none;padding-left:20px;">Diagrama Entidad Relaciones</td><td style="border:none;text-align:right;">10</td></tr>
<tr><td style="border:none;padding-left:20px;">Diagrama de Objetos</td><td style="border:none;text-align:right;">10</td></tr>
<tr><td style="border:none;color:#1F5C99;">Referencias</td><td style="border:none;text-align:right;color:#1F5C99;">11</td></tr>
<tr><td style="border:none;color:#1F5C99;">Entregables del Sprint 0</td><td style="border:none;text-align:right;color:#1F5C99;">12</td></tr>
<tr><td style="border:none;color:#1F5C99;">Anexo 1: Hoja de Identificación del Proyecto</td><td style="border:none;text-align:right;color:#1F5C99;">13</td></tr>
<tr><td style="border:none;color:#1F5C99;">Anexo 2: Hoja de Diseño Técnico</td><td style="border:none;text-align:right;color:#1F5C99;">14</td></tr>
<tr><td style="border:none;color:#1F5C99;">Anexo 3: Identificación de Requisitos Funcionales</td><td style="border:none;text-align:right;color:#1F5C99;">15</td></tr>
<tr><td style="border:none;color:#1F5C99;">Anexo 4: Definición de Requisitos No Funcionales</td><td style="border:none;text-align:right;color:#1F5C99;">16</td></tr>
<tr><td style="border:none;color:#1F5C99;">Anexo 5: Documento con visión del producto</td><td style="border:none;text-align:right;color:#1F5C99;">17</td></tr>
</table>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 2</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ INTRODUCCIÓN ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Introducción</h1>
<p class="indent">El presente proyecto corresponde al desarrollo del Módulo de Gestión Financiera y
Contable del Sistema ERP modular en el marco del curso Taller de Procesos ERP de la Escuela
Profesional de Ingeniería de Software y Sistemas de la Universidad Nacional de Juliaca.</p>
<p class="indent"><strong>Proyecto:</strong> Sistema ERP – Módulo de Gestión Financiera y Contable.</p>
<p class="indent"><strong>Alcance:</strong> Aplicación de escritorio en C# con interfaz gráfica para la
gestión automatizada de planillas salariales (AFP, ONP, CTS, gratificaciones) y la administración
contable bajo la normativa tributaria SUNAT, con base de datos PostgreSQL.</p>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 3</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ OBJETIVO ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Objetivo</h1>
<h2>Objetivo general</h2>
<p class="indent">Aplicar los procesos, técnicas y herramientas de la ingeniería de software en el
desarrollo del Módulo de Gestión Financiera y Contable del sistema ERP, bajo la metodología ágil
Scrum, para automatizar el cálculo de planillas, la gestión contable y el cumplimiento de la
normativa tributaria SUNAT en organizaciones empresariales peruanas.</p>

<h2>Objetivos específicos</h2>
<ol class="indent">
<li>Elaborar la especificación de requisitos del módulo financiero (funcionales y no funcionales)
mediante historias de usuario y criterios de aceptación, gestionándolos en un backlog de producto bajo Scrum.</li>
<li>Diseñar la arquitectura del software del módulo (capas: presentación en C#, lógica de negocio,
acceso a datos en PostgreSQL) y documentarla con diagramas UML (clases, secuencia, entidad-relaciones).</li>
<li>Implementar el módulo de planillas con cálculo automático de sueldos, beneficios (CTS,
gratificaciones) y descuentos (AFP, ONP), aplicando control de versiones con Git.</li>
<li>Implementar el módulo contable SUNAT con generación automatizada del Libro de Compras,
Libro de Ventas y reportes financieros, garantizando el cumplimiento de la normativa tributaria.</li>
</ol>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 4</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ VISIÓN DEL PRODUCTO ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Visión del Producto</h1>
<p>Usuarios principales: administradores financieros, contadores y jefes de RRHH que necesitan
gestionar planillas de personal y registros contables según la normativa SUNAT.</p>
<p>Historias de usuario iniciales:</p>
<ul>
<li>Como contador, quiero registrar comprobantes de compra y venta para generar automáticamente el Libro de Compras y Libro de Ventas conforme a la normativa SUNAT.</li>
<li>Como administrador de RRHH, quiero calcular automáticamente los sueldos y descuentos del personal para generar el reporte de planilla mensual en PDF.</li>
<li>Como gerente financiero, quiero visualizar los reportes de balance y estado de resultados para apoyar la toma de decisiones empresariales.</li>
</ul>

<h2>Modelo de Sistema</h2>
<p>Identificación de entradas, procesos y salidas del módulo financiero.</p>
<p>Representación en diagrama de bloques sistémico (Input → Procesamiento → Output).</p>
<p>Ejemplo: Datos de empleado → Cálculo AFP/ONP + CTS + vacaciones → Reporte de planilla registrado en BD.</p>

<h2>Variables del Sistema</h2>
<p>Variables de estado: número de empleados activos, total de planilla mensual, saldo contable.</p>
<p>Variables de control: porcentajes AFP/ONP (10 %/13 %), tasa IGV (18 %), tasas de renta.</p>
<p>Variables de salida: reportes de planilla, Libro de Compras, Libro de Ventas, balances financieros.</p>

<h2>Relaciones Causales</h2>
<p>Diagramas de causalidad que muestran cómo las variables se influyen mutuamente.</p>
<p>Ejemplo: Mayor número de empleados → Mayor tiempo de cálculo → Mayor carga en PostgreSQL.</p>
<p>Ejemplo: Datos tributarios actualizados → Cálculo correcto de IGV → Cumplimiento SUNAT.</p>

<h2>Retroalimentación</h2>
<p>Identificación de bucles de retroalimentación:</p>
<p>Positivo: más transacciones registradas → más historial contable → mejores reportes financieros.</p>
<p>Negativo: errores en datos tributarios → reportes incorrectos → mayor tiempo de corrección → menor productividad.</p>

<h2>Modelo Dinámico Simplificado</h2>
<p>Stock: total de registros de empleados y transacciones contables acumuladas.</p>
<p>Flujos: tasa de ingreso de nuevos empleados y registro de transacciones por período.</p>
<p>Feedback: capacidad del sistema para procesar nóminas y reportes tributarios en tiempo real.</p>

<h2>Indicadores de Desempeño</h2>
<p>Tiempo de cálculo de planilla mensual para 100 empleados (objetivo: &lt; 30 segundos).</p>
<p>Número de reportes SUNAT generados correctamente vs. con errores de validación.</p>
<p>Nivel de satisfacción del usuario con la interfaz del módulo financiero.</p>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 5</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ PLANIFICACIÓN SPRINT 0 ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Planificación – Sprint 0</h1>
<h2>Roles del equipo Scrum</h2>

<p class="indent"><span style="color:#2E74B5;font-weight:bold;">Product Owner</span><br>
Docente del Curso – M.Sc. Juan Carlos Pinto Larico.</p>
<p class="indent"><span style="color:#2E74B5;font-weight:bold;">Sprint</span><br>
Alvis Danival Quispe Huayta – Analista de Requisitos.</p>
<p class="indent"><span style="color:#2E74B5;font-weight:bold;">Frontend</span><br>
Luis Fernando Cutiri Vilca – Diseñador de Interfaz de Usuario.</p>
<p class="indent"><span style="color:#2E74B5;font-weight:bold;">Backend</span><br>
Elias Ronald Ticona Callata – Desarrollador de Lógica de Aplicación.</p>
<p class="indent"><span style="color:#2E74B5;font-weight:bold;">Arquitecto y Administrador DB</span><br>
Edison David Supo Cruz – Encargado de elaborar el diagrama de clases y esquema de BD.</p>

<h2>Backlog inicial del producto</h2>
<ul>
<li>Registro y gestión de datos de empleados (nombre, cargo, salario base).</li>
<li>Cálculo automático de planilla con AFP, ONP, CTS y gratificaciones.</li>
<li>Generación de reportes de pago mensuales en formato PDF.</li>
<li>Registro de comprobantes de compra y venta con datos SUNAT.</li>
<li>Generación automática del Libro de Compras y Libro de Ventas.</li>
<li>Integración de tasas tributarias SUNAT (IGV 18 %, renta de 5.ª categoría).</li>
<li>Generación de reportes financieros: balance general y estado de resultados.</li>
<li>Autenticación de usuarios con control de acceso por roles.</li>
<li>Exportación de reportes a formatos PDF y Excel.</li>
</ul>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 6</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ ANÁLISIS DE REQUISITOS ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Análisis de Requisitos</h1>
<h2>Requisitos funcionales</h2>
<table>
<tr><th>ID</th><th>Nombre del Requisito</th><th>Requisito Funcional Redactado</th></tr>
<tr><td>RF-001</td><td>Gestión de Empleados</td><td>El sistema debe permitir registrar, editar y gestionar los datos del personal para el administrador de RRHH con el fin de mantener actualizada la nómina.</td></tr>
<tr><td>RF-002</td><td>Cálculo de Planillas</td><td>El sistema debe permitir calcular automáticamente sueldos, AFP, ONP y CTS para el módulo de planillas con el fin de generar la planilla mensual en forma precisa.</td></tr>
<tr><td>RF-003</td><td>Reporte de Pago</td><td>El sistema debe permitir generar reportes de pago en PDF para el administrador financiero con el fin de documentar los pagos realizados al personal.</td></tr>
<tr><td>RF-004</td><td>Registro Contable</td><td>El sistema debe permitir registrar comprobantes de compra y venta para el contador con el fin de mantener el registro tributario actualizado.</td></tr>
<tr><td>RF-005</td><td>Libro de Compras y Ventas</td><td>El sistema debe permitir generar el Libro de Compras y Libro de Ventas según formato SUNAT para el contador con el fin de cumplir las obligaciones tributarias.</td></tr>
<tr><td>RF-006</td><td>Normativa Tributaria</td><td>El sistema debe aplicar automáticamente la normativa tributaria vigente (IGV 18 %, renta) con el fin de garantizar el cumplimiento fiscal.</td></tr>
<tr><td>RF-007</td><td>Reportes Financieros</td><td>El sistema debe generar reportes de balance general y estado de resultados para la gerencia con el fin de apoyar la toma de decisiones.</td></tr>
<tr><td>RF-008</td><td>Autenticación</td><td>El sistema debe autenticar usuarios mediante credenciales seguras para el administrador con el fin de controlar el acceso a información financiera sensible.</td></tr>
</table>

<h2>Requisitos no funcionales</h2>
<table>
<tr><th>ID</th><th>Categoría</th><th>Criterio Medible</th><th>Requisito No Funcional Redactado</th></tr>
<tr><td>RNF-001</td><td>Rendimiento</td><td>Planilla ≤ 30 s / 100 empleados</td><td>El sistema debe calcular la planilla de 100 empleados con tiempo de respuesta máximo de 30 segundos.</td></tr>
<tr><td>RNF-002</td><td>Seguridad</td><td>Cifrado AES-256, roles</td><td>El sistema debe cifrar credenciales y datos financieros con AES-256 y gestión de roles de acceso.</td></tr>
<tr><td>RNF-003</td><td>Usabilidad</td><td>Tareas frecuentes en ≤ 3 clics</td><td>La interfaz debe permitir completar tareas frecuentes en no más de 3 interacciones.</td></tr>
<tr><td>RNF-004</td><td>Compatibilidad</td><td>Windows 10+, .NET 4.8/.NET Core</td><td>El sistema debe operar en Windows 10 y superiores con .NET Framework 4.8 o .NET Core.</td></tr>
<tr><td>RNF-005</td><td>Mantenibilidad</td><td>Módulos independientes documentados</td><td>La arquitectura modular debe permitir actualizar un módulo sin afectar los demás.</td></tr>
</table>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 7</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ DIAGRAMAS UML ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Diagramas UML</h1>

<h2>Diagrama de Casos de Uso</h2>
<p>Actores: Administrador RRHH, Contador, Gerente Financiero, Sistema.</p>
<p>Casos de uso identificados:</p>
<ul>
<li>Registrar empleado</li>
<li>Calcular planilla mensual</li>
<li>Generar reporte de pago (PDF)</li>
<li>Registrar comprobante de compra / venta</li>
<li>Generar Libro de Compras y Libro de Ventas</li>
<li>Aplicar normativa tributaria SUNAT</li>
<li>Generar reporte financiero y balance</li>
<li>Autenticar usuario</li>
</ul>
<p class="italic-note">Figura 1: Diagrama de Casos de Uso – elaborar en Visual Paradigm (https://online.visual-paradigm.com/)</p>

<h2>Diagrama de Clases</h2>
<p>Clases principales del módulo Gestión Financiera y Contable:</p>
<ul>
<li><strong>Empleado:</strong> id:int, nombre:String, cargo:String, salarioBase:Decimal; calcularSueldo(), calcularDescuentos().</li>
<li><strong>Planilla:</strong> id:int, periodo:String, totalBruto:Decimal, totalDescuentos:Decimal, totalNeto:Decimal; generar(), exportarPDF().</li>
<li><strong>DetallePlanilla:</strong> idEmpleado:int, sueldo:Decimal, afp:Decimal, onp:Decimal, cts:Decimal; calcular().</li>
<li><strong>Comprobante:</strong> id:int, tipo:String, fecha:Date, ruc:String, monto:Decimal, igv:Decimal; registrar(), validar().</li>
<li><strong>LibroContable:</strong> id:int, tipo:String, periodo:String; generar(), exportar(), validarSUNAT().</li>
<li><strong>ReporteFinanciero:</strong> id:int, tipo:String, fecha:Date; generar(), exportarPDF().</li>
<li><strong>Usuario:</strong> id:int, username:String, passwordHash:String, rol:String; login(), logout(), verificarPermiso().</li>
<li><strong>BaseDatos:</strong> conexion:String; ejecutarConsulta(), guardarRegistro(), iniciarTransaccion().</li>
</ul>
<p class="italic-note">Figura 2: Diagrama de Clases – elaborar en Visual Paradigm</p>

<h2>Diagrama de Secuencia</h2>
<p class="italic-note">Figura 3: Cálculo de Planilla Mensual</p>
<ol class="indent">
<li>Administrador RRHH selecciona el período en la interfaz.</li>
<li>Interfaz envía solicitud de cálculo al módulo Planilla.</li>
<li>Planilla consulta la lista de empleados activos en BaseDatos.</li>
<li>BaseDatos retorna empleados con salarios base y configuración de descuentos.</li>
<li>Planilla ejecuta el cálculo de sueldos, AFP/ONP, CTS y gratificaciones.</li>
<li>Planilla guarda los resultados en BaseDatos (tabla DetallePlanilla).</li>
<li>Interfaz muestra el reporte de planilla y opciones de exportación.</li>
</ol>
<p class="italic-note">Figura 3: Diagrama de Secuencia – elaborar en Visual Paradigm</p>

<h2>Clase Base Datos</h2>
<p class="indent">Atributos: conexion:String, esquema:String;
Métodos: ejecutarConsulta(), guardarRegistro(), iniciarTransaccion(), confirmarTransaccion(), revertirTransaccion().</p>

<h2>Diagrama Entidad Relaciones</h2>
<ul>
<li>Empleado (1) → (N) Planilla: un empleado tiene múltiples registros de planilla.</li>
<li>Planilla (1) → (N) DetallePlanilla: cada planilla contiene detalles de pago por empleado.</li>
<li>Comprobante (N) → (1) LibroContable: múltiples comprobantes pertenecen a un libro por período.</li>
<li>Usuario (N) ↔ (M) Rol: los usuarios tienen roles que determinan sus permisos.</li>
</ul>
<p class="italic-note">Figura 4: Diagrama Entidad-Relaciones – elaborar en Visual Paradigm</p>

<h2>Diagrama de Objetos</h2>
<ul>
<li>emp001 : Empleado → nombre = "María López", cargo = "Contadora", salarioBase = 2 800.00</li>
<li>plan2026_05 : Planilla → periodo = "Mayo 2026", totalBruto = 2 800.00, totalDescuentos = 364.00, totalNeto = 2 436.00</li>
<li>comp001 : Comprobante → tipo = "Factura", ruc = "20123456789", monto = 1 180.00, igv = 180.00</li>
<li>Relación: emp001 → plan2026_05 (tiene planilla en Mayo 2026)</li>
<li>Relación: comp001 → libro2026_05 : LibroVentas (registrado en Libro de Ventas Mayo 2026)</li>
</ul>
<p class="italic-note">Figura 5: Diagrama de Objetos – elaborar en Visual Paradigm</p>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 8</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ REFERENCIAS ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Referencias</h1>
<p style="padding-left:30px;text-indent:-30px;">SUNAT. (2026). <em>Normativa tributaria peruana – Libros Contables Electrónicos.</em> Lima, Perú: SUNAT.</p>
<p style="padding-left:30px;text-indent:-30px;">Schwaber, K., &amp; Sutherland, J. (2020). <em>La Guía Scrum: Las reglas del juego.</em> Scrum.org.</p>
<p style="padding-left:30px;text-indent:-30px;">Microsoft. (2024). <em>C# programming guide (.NET documentation).</em> Microsoft Learn.</p>
<p style="padding-left:30px;text-indent:-30px;">PostgreSQL Global Development Group. (2024). <em>PostgreSQL 16 Documentation.</em></p>
<p style="padding-left:30px;text-indent:-30px;">Pressman, R. S., &amp; Maxim, B. R. (2015). <em>Ingeniería del software: Un enfoque práctico</em> (8.ª ed.). McGraw-Hill.</p>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 9</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ ENTREGABLES SPRINT 0 ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Entregables del Sprint 0</h1>
<ol class="indent">
<li>Hoja de Identificación del Proyecto.</li>
<li>Hoja de Diseño Técnico.</li>
<li>Identificación de Requisitos Funcionales.</li>
<li>Definición de Requisitos No Funcionales.</li>
<li>Documento con visión del producto – se detalla el funcionamiento del aplicativo con imágenes y capturas de pantallas.</li>
</ol>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 10</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ ANEXO 1 ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Anexo 1: Hoja de Identificación del Proyecto</h1>
<br>
<p><strong>1. Información General del Proyecto</strong></p>
<table>
<tr><th style="width:35%;">Campo</th><th>Valor</th></tr>
<tr><td><strong>Nombre del Proyecto:</strong></td><td>Sistema ERP – Módulo de Gestión Financiera y Contable</td></tr>
<tr><td><strong>Código del Proyecto:</strong></td><td>ERP-GFC-001-2026</td></tr>
<tr><td><strong>Líder de Proyecto:</strong></td><td>Alvis Danival Quispe Huayta</td></tr>
<tr><td><strong>Fecha de Creación:</strong></td><td>23 de mayo de 2026</td></tr>
<tr><td><strong>Versión:</strong></td><td>1.0.0.0</td></tr>
</table>
<br>
<p><strong>2. Matriz de Requisitos Funcionales:</strong> Esta tabla permite una visión global y rápida de las funcionalidades identificadas.</p>
<table>
<tr><th>ID</th><th>Nombre del Requisito</th><th>Descripción Breve</th><th>Prioridad</th></tr>
<tr><td>RF-001</td><td>Gestión de Empleados</td><td>Registrar, editar y consultar datos del personal.</td><td>Alta</td></tr>
<tr><td>RF-002</td><td>Cálculo de Planillas</td><td>Cálculo automático de sueldos, AFP, ONP, CTS.</td><td>Alta</td></tr>
<tr><td>RF-003</td><td>Reporte de Pago</td><td>Exportar boletas de pago en PDF.</td><td>Alta</td></tr>
<tr><td>RF-004</td><td>Registro Contable</td><td>Registrar comprobantes de compra y venta.</td><td>Alta</td></tr>
<tr><td>RF-005</td><td>Libros SUNAT</td><td>Generar Libro de Compras y Libro de Ventas.</td><td>Alta</td></tr>
<tr><td>RF-006</td><td>Normativa Tributaria</td><td>Aplicar tasas IGV y renta vigentes según SUNAT.</td><td>Alta</td></tr>
<tr><td>RF-007</td><td>Reportes Financieros</td><td>Generar balance general y estado de resultados.</td><td>Media</td></tr>
<tr><td>RF-008</td><td>Autenticación</td><td>Login con credenciales y control de acceso por roles.</td><td>Alta</td></tr>
</table>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 11</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ ANEXO 2 ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Anexo 2: Hoja de Diseño Técnico</h1>
<p><strong>Proyecto:</strong> Sistema ERP – Módulo de Gestión Financiera y Contable &nbsp;
<strong>Tecnologías:</strong> C#, PostgreSQL, PDO &nbsp;
<strong>Metodología:</strong> Ágil – Scrum &nbsp;
<strong>Versión:</strong> 1.0 &nbsp;
<strong>Autor:</strong> Equipo de desarrollo – UNAJ &nbsp;
<strong>Fecha:</strong> Mayo 2026</p>

<p><strong>1. Introducción</strong></p>
<p>Este documento describe el diseño técnico del módulo, incluyendo arquitectura, componentes y
diagramas de interacción. El objetivo es garantizar una implementación modular, escalable y
mantenible que cumpla los requisitos del negocio y la normativa SUNAT.</p>

<p><strong>2. Arquitectura del Sistema</strong></p>
<ul>
<li><strong>Capa de Presentación (UI):</strong>
  <ul><li>Interfaz gráfica en C# (Windows Forms / WPF).</li>
  <li>Formularios: gestión de empleados, registro contable, visualización de reportes.</li></ul>
</li>
<li><strong>Capa de Lógica de Negocio:</strong>
  <ul><li>Módulo Planillas: cálculo automático de sueldos, AFP, ONP, CTS.</li>
  <li>Módulo Contable SUNAT: aplicación de normativa y generación de libros.</li>
  <li>Módulo Reportes: generación de balances y estados financieros.</li></ul>
</li>
<li><strong>Capa de Datos:</strong>
  <ul><li>Base de datos PostgreSQL.</li>
  <li>Tablas: Empleados, Planillas, DetallePlanilla, Comprobantes, LibrosContables, Usuarios.</li>
  <li>Procedimientos almacenados PL/pgSQL para cálculo de planillas y reportes.</li></ul>
</li>
</ul>

<p><strong>3. Componentes Principales</strong></p>
<ul>
<li><strong>Componente Empleado:</strong> gestiona el registro y consulta de datos del personal activo.</li>
<li><strong>Componente Planilla:</strong> ejecuta el cálculo automático de sueldos y descuentos con PL/pgSQL.</li>
<li><strong>Componente ContabilidadSUNAT:</strong> administra comprobantes y genera libros contables.</li>
<li><strong>Componente Reporte:</strong> genera y exporta reportes financieros en PDF y Excel.</li>
<li><strong>Componente BaseDatos:</strong> gestiona la conexión segura y consultas a PostgreSQL mediante PDO.</li>
<li><strong>Componente Interfaz:</strong> presenta formularios, opciones y resultados al usuario final.</li>
</ul>

<p><strong>4. Diagrama de Interacción (Secuencia)</strong></p>
<p><strong>Escenario: Generación del Libro de Ventas Mensual</strong></p>
<ol class="indent">
<li>Contador selecciona el período en la interfaz de gestión contable.</li>
<li>Interfaz solicita al módulo ContabilidadSUNAT la generación del Libro de Ventas.</li>
<li>ContabilidadSUNAT consulta comprobantes de venta del período en BaseDatos.</li>
<li>BaseDatos retorna comprobantes con montos e IGV.</li>
<li>ContabilidadSUNAT valida los comprobantes contra la normativa SUNAT.</li>
<li>ContabilidadSUNAT estructura el Libro de Ventas y lo guarda en BaseDatos.</li>
<li>Interfaz muestra el Libro de Ventas y ofrece exportación al Contador.</li>
</ol>

<p><strong>5. Consideraciones Técnicas</strong></p>
<ul>
<li><strong>Lenguaje:</strong> C# (.NET Core).</li>
<li><strong>Integración PostgreSQL:</strong> acceso mediante PDO con SSL y procedimientos almacenados PL/pgSQL.</li>
<li><strong>Normativa SUNAT:</strong> tablas de configuración con tasas IGV, renta y formatos de libros electrónicos.</li>
<li><strong>Patrones de diseño:</strong> MVC, Singleton (conexión BD), Repository (abstracción de datos).</li>
</ul>

<p><strong>6. Criterios de Aceptación</strong></p>
<ul>
<li>La arquitectura debe permitir agregar nuevos módulos sin modificar la lógica del módulo financiero.</li>
<li>Cada operación contable debe registrarse con trazabilidad completa (usuario, fecha, comprobante, resultado).</li>
<li>El Libro de Compras y Ventas debe cumplir el formato vigente SUNAT para libros electrónicos.</li>
<li>El cálculo de planillas debe ser verificable con tolerancia de ± S/ 0.01.</li>
</ul>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 12</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ ANEXO 3 ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Anexo 3: Identificación de Requisitos Funcionales</h1>
<br>
<p><strong>Instrumento 1: Identificación de Requisitos Funcionales</strong></p>
<p><strong>Contexto del sistema</strong></p>
<ul>
<li>Nombre del sistema: SISTEMA ERP – MÓDULO DE GESTIÓN FINANCIERA Y CONTABLE (C# – PostgreSQL – PDO – PL/pgSQL)</li>
<li>Breve descripción: Módulo ERP para gestión automatizada de planillas de personal y contabilidad SUNAT.</li>
</ul>

<p><strong>Pasos de trabajo</strong></p>
<ol>
<li><strong>Identificar actores principales</strong>
  <ul><li>¿Quiénes usarán el sistema? → Administrador RRHH, Contador, Gerente Financiero, Administrador del Sistema.</li>
  <li>¿Qué roles tienen? → RRHH gestiona empleados y planillas; Contador gestiona comprobantes y libros; Gerente visualiza reportes.</li></ul>
</li>
<li><strong>Definir funciones esperadas</strong>
  <ul><li>¿Qué tareas debe permitir? → Registrar empleados, calcular planillas, registrar comprobantes, generar libros SUNAT.</li>
  <li>¿Qué entradas/salidas? → Entrada: datos de empleados y comprobantes. Salida: planillas PDF, libros contables, balances.</li></ul>
</li>
<li><strong>Redactar requisitos funcionales</strong>
  <ul><li>Formato: <em>"El sistema debe permitir [acción] para [actor] con el fin de [objetivo]."</em></li></ul>
</li>
</ol>

<p><strong>Tabla de registro</strong></p>
<table>
<tr><th>Nº</th><th>Actor</th><th>Acción esperada</th><th>Requisito funcional redactado</th></tr>
<tr><td>1</td><td>Administrador RRHH</td><td>Registrar datos de empleados</td><td>El sistema debe permitir registrar, editar y consultar datos del personal para el Administrador RRHH con el fin de mantener actualizada la nómina.</td></tr>
<tr><td>2</td><td>Administrador RRHH</td><td>Calcular planilla mensual</td><td>El sistema debe permitir calcular automáticamente sueldos, AFP y ONP para el Administrador RRHH con el fin de generar la planilla mensual precisa.</td></tr>
<tr><td>3</td><td>Administrador RRHH</td><td>Generar reporte de pago</td><td>El sistema debe permitir generar boletas de pago en PDF para el Administrador RRHH con el fin de documentar los pagos del personal.</td></tr>
<tr><td>4</td><td>Contador</td><td>Registrar comprobantes</td><td>El sistema debe permitir registrar comprobantes de compra y venta para el Contador con el fin de mantener el registro contable actualizado.</td></tr>
<tr><td>5</td><td>Contador</td><td>Generar libros SUNAT</td><td>El sistema debe permitir generar el Libro de Compras y Ventas para el Contador con el fin de cumplir las obligaciones tributarias ante la SUNAT.</td></tr>
<tr><td>6</td><td>Gerente Financiero</td><td>Visualizar reportes</td><td>El sistema debe permitir generar balance general y estado de resultados para el Gerente con el fin de apoyar la toma de decisiones.</td></tr>
<tr><td>7</td><td>Administrador Sistema</td><td>Gestionar accesos</td><td>El sistema debe permitir crear y modificar cuentas con roles para el Administrador con el fin de controlar el acceso al sistema.</td></tr>
</table>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 13</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ ANEXO 4 ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Anexo 4: Definición de Requisitos No Funcionales</h1>
<br>
<p><strong>Instrumento 2: Definición de Requisitos No Funcionales</strong></p>
<p><strong>Contexto del sistema</strong></p>
<ul>
<li>Nombre del sistema: SISTEMA ERP – MÓDULO DE GESTIÓN FINANCIERA Y CONTABLE (T. FORM 1 280×720)</li>
<li>Breve descripción: Sistema de escritorio en C# para gestión de planillas y contabilidad SUNAT.</li>
</ul>

<p><strong>Categorías sugeridas</strong></p>
<ol>
<li><strong>Rendimiento</strong> (tiempo de respuesta, capacidad de usuarios concurrentes).</li>
<li><strong>Seguridad</strong> (autenticación, cifrado, control de acceso).</li>
<li><strong>Usabilidad</strong> (facilidad de uso, accesibilidad, interfaz amigable).</li>
<li><strong>Compatibilidad</strong> (sistemas operativos, versiones de .NET).</li>
<li><strong>Mantenibilidad</strong> (facilidad de actualización, documentación).</li>
</ol>

<p><strong>Pasos de trabajo</strong></p>
<ol>
<li>Seleccionar categorías relevantes para el sistema financiero.</li>
<li>Definir criterios medibles (ejemplo: "cálculo de planilla &lt; 30 s para 100 empleados").</li>
<li>Redactar: <em>"El sistema debe [característica] con un nivel de [criterio medible]."</em></li>
</ol>

<p><strong>Tabla de registro</strong></p>
<table>
<tr><th>Nº</th><th>Categoría</th><th>Criterio medible</th><th>Requisito no funcional redactado</th></tr>
<tr><td>1</td><td>Rendimiento</td><td>Planilla ≤ 30 s / 100 empleados</td><td>El sistema debe calcular la planilla de 100 empleados con un nivel de respuesta máximo de 30 segundos.</td></tr>
<tr><td>2</td><td>Seguridad</td><td>Cifrado AES-256, roles de acceso</td><td>El sistema debe proteger credenciales y datos financieros con un nivel de cifrado AES-256 y control por roles.</td></tr>
<tr><td>3</td><td>Usabilidad</td><td>Tareas frecuentes en ≤ 3 clics</td><td>La interfaz debe ser intuitiva con un nivel de usabilidad que permita completar tareas frecuentes en máximo 3 interacciones.</td></tr>
<tr><td>4</td><td>Compatibilidad</td><td>Windows 10+, .NET 4.8/.NET Core</td><td>El sistema debe operar en Windows 10 y superiores con un nivel de compatibilidad que incluya .NET Framework 4.8.</td></tr>
<tr><td>5</td><td>Mantenibilidad</td><td>Módulos independientes y documentados</td><td>La arquitectura debe ser modular con un nivel de mantenibilidad que permita actualizar un módulo sin afectar los demás.</td></tr>
</table>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 14</span>
</div>
<div class="page-break"></div>

<!-- ══════════════ ANEXO 5 ══════════════ -->
<div class="page-header">
<strong>UNIVERSIDAD NACIONAL DE JULIACA</strong><br>
FACULTAD CIENCIAS DE LA INGENIERÍA<br>
ESCUELA PROFESIONAL  INGENIERÍA DE SOFTWARE Y SISTEMAS
</div>

<h1>Anexo 5: Documento con visión del producto</h1>
<br>
<p>En esta sección se detalla el funcionamiento del aplicativo mediante imágenes y capturas de
pantalla del Sistema ERP – Módulo de Gestión Financiera y Contable, incluyendo los principales
formularios y flujos de trabajo.</p>
<p>[Nota: Las capturas de pantalla y mockups de la interfaz serán incorporados durante el desarrollo
del Sprint 1. Para el Sprint 0 se presentan las descripciones de los wireframes de baja fidelidad
de los módulos principales.]</p>

<p><strong style="color:#2E74B5;">Módulo de Planillas – Wireframes:</strong></p>
<ul>
<li>Formulario de registro de empleados: nombre, cargo, DNI, salario base, AFP/ONP, fecha de ingreso.</li>
<li>Pantalla de cálculo de planilla con tabla de resultados por empleado (bruto, descuentos, neto).</li>
<li>Vista de reporte de pago con totales y opción de exportación a PDF.</li>
</ul>

<p><strong style="color:#2E74B5;">Módulo Contable SUNAT – Wireframes:</strong></p>
<ul>
<li>Formulario de registro de comprobantes con validación de RUC y cálculo automático de IGV.</li>
<li>Vista del Libro de Compras con filtro por período, totales de base imponible e IGV.</li>
<li>Vista del Libro de Ventas con validación de formato SUNAT.</li>
<li>Panel de reportes financieros: balance general y estado de resultados por período.</li>
</ul>

<div class="page-footer">
<span>CURSO: TALLER DE PROCESOS ERP/ ERP PROCESS WORKSHOP<br>DOCENTE: M.SC. JUAN CARLOS PINTO L.</span>
<span>P á g i n a &nbsp; 15</span>
</div>

</body></html>"""

    html_path = os.path.join(OUT_DIR, "Entregable_1_ERP_GestionFinanciera.html")
    pdf_path  = os.path.join(OUT_DIR, "Entregable_1_ERP_GestionFinanciera.pdf")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)

    from weasyprint import HTML as WP_HTML
    WP_HTML(filename=html_path).write_pdf(pdf_path)
    print(f"[OK] PDF guardado: {pdf_path}")
    return pdf_path


if __name__ == "__main__":
    print("=== Generando Entregable 1 – ERP Gestión Financiera y Contable ===")
    docx_out = build_docx()
    pdf_out  = build_pdf()
    print("\n=== LISTO ===")
    print(f"DOCX: {docx_out}")
    print(f"PDF : {pdf_out}")
