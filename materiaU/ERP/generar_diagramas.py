#!/usr/bin/env python3
"""
Genera 25 diagramas UML para el Entregable 1 ERP:
  - 5 diagramas generales del sistema
  - 5 diagramas por cada integrante (Alvis, Elias, Luis, Edison)
  - 1 diagrama de normalización de BD para Edison
Salida: PNG en output/diagramas/
"""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = "/home/elias/unaj/calidad/apaquarto/materiaU/ERP/output/diagramas"
os.makedirs(OUT, exist_ok=True)

BLUE   = "#1F5C99"
LBLUE  = "#2E74B5"
LLBLUE = "#D9E2F3"
GREEN  = "#1E7A45"
LGREEN = "#C6EFCE"
ORANGE = "#9C4A00"
LORANGE= "#FCE4D6"
PURPLE = "#5C3D99"
LPURPLE= "#E2D9F3"
WHITE  = "white"
GREY   = "#EEEEEE"
BLACK  = "#111111"
DKGREY = "#444444"

# ─────────────────────────────────────────────────────────────
# Helpers genéricos
# ─────────────────────────────────────────────────────────────
def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  [+] {path}")
    return path

def rect(ax, x, y, w, h, fc=WHITE, ec=BLACK, lw=1.2, zorder=2):
    r = FancyBboxPatch((x, y), w, h,
        boxstyle="square,pad=0", fc=fc, ec=ec, lw=lw, zorder=zorder)
    ax.add_patch(r)
    return r

def txt(ax, x, y, s, size=8, color=BLACK, bold=False, ha="center", va="center", zorder=4):
    weight = "bold" if bold else "normal"
    return ax.text(x, y, s, fontsize=size, color=color, fontweight=weight,
                   ha=ha, va=va, zorder=zorder, wrap=True)

def arrow(ax, x1, y1, x2, y2, style="-|>", color=BLACK, lw=1.2, zorder=3):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle=style, color=color, lw=lw),
        zorder=zorder)

def line(ax, x1, y1, x2, y2, color=BLACK, lw=1.2, ls="-", zorder=3):
    ax.plot([x1, x2], [y1, y2], color=color, lw=lw, ls=ls, zorder=zorder)

def actor(ax, cx, cy, label, size=7.5, color=BLACK):
    head = plt.Circle((cx, cy + 0.55), 0.18, fc=WHITE, ec=color, lw=1.2, zorder=3)
    ax.add_patch(head)
    line(ax, cx, cy + 0.37, cx, cy, color=color)
    line(ax, cx - 0.28, cy + 0.22, cx + 0.28, cy + 0.22, color=color)
    line(ax, cx, cy, cx - 0.22, cy - 0.32, color=color)
    line(ax, cx, cy, cx + 0.22, cy - 0.32, color=color)
    txt(ax, cx, cy - 0.52, label, size=size, ha="center", color=color)

def ellipse_uc(ax, cx, cy, rx=1.4, ry=0.36, fc=LLBLUE, ec=LBLUE, label="", lsize=7):
    e = mpatches.Ellipse((cx, cy), 2*rx, 2*ry, fc=fc, ec=ec, lw=1.3, zorder=2)
    ax.add_patch(e)
    if label:
        txt(ax, cx, cy, label, size=lsize, color=BLUE)

def class_box(ax, x, y, w, name, attrs, methods, hdr_fc=LLBLUE, hdr_color=BLUE):
    lh = 0.24
    attr_h = max(len(attrs), 1) * lh + 0.08
    meth_h = max(len(methods), 1) * lh + 0.08
    name_h = 0.34
    rect(ax, x, y - name_h, w, name_h, fc=hdr_fc, ec=BLACK)
    txt(ax, x + w/2, y - name_h/2, name, size=7.5, bold=True, color=hdr_color)
    rect(ax, x, y - name_h - attr_h, w, attr_h, fc=WHITE, ec=BLACK)
    for i, a in enumerate(attrs):
        txt(ax, x + 0.07, y - name_h - 0.07 - i*lh - lh/2, a, size=6.2, ha="left", color=DKGREY)
    rect(ax, x, y - name_h - attr_h - meth_h, w, meth_h, fc=WHITE, ec=BLACK)
    for i, m in enumerate(methods):
        txt(ax, x + 0.07, y - name_h - attr_h - 0.07 - i*lh - lh/2, m, size=6.2, ha="left", color=DKGREY)
    return name_h + attr_h + meth_h

def obj_box(ax, x, y, w, instance, classname, attrs, hdr_fc=LLBLUE, hdr_color=BLUE):
    lh = 0.25
    hdr_h = 0.36
    body_h = max(len(attrs), 1) * lh + 0.08
    rect(ax, x, y, w, hdr_h, fc=hdr_fc, ec=hdr_color, lw=1.4)
    txt(ax, x + w/2, y + hdr_h/2, f"{instance}:{classname}", size=7.5, bold=True, color=hdr_color)
    line(ax, x+0.08, y+hdr_h*0.22, x+w-0.08, y+hdr_h*0.22, color=hdr_color, lw=0.7)
    rect(ax, x, y - body_h, w, body_h, fc=WHITE, ec=hdr_color, lw=1.4)
    for i, a in enumerate(attrs):
        txt(ax, x + 0.1, y - 0.07 - i*lh - lh/2, a, size=6.5, ha="left", color=DKGREY)
    return (x+w/2, y+hdr_h, x+w/2, y-body_h, x, y+hdr_h/2, x+w, y+hdr_h/2)

def seq_setup(ax, participants, top_y=8.3, bot_y=0.5):
    bw, bh = 1.5, 0.44
    for px, label, fc in participants:
        rect(ax, px-bw/2, top_y, bw, bh, fc=fc, ec=LBLUE, lw=1.3)
        txt(ax, px, top_y+bh/2, label, size=7.5, bold=True, color=BLUE)
        line(ax, px, top_y, px, bot_y, color=DKGREY, lw=0.9, ls="--")

def seq_msg(ax, fx, tx, y, label, mtype="sync"):
    col = DKGREY if mtype == "return" else BLACK
    ls  = "--"    if mtype == "return" else "-"
    sty = "->"    if mtype == "return" else "-|>"
    ax.annotate("", xy=(tx, y), xytext=(fx, y),
        arrowprops=dict(arrowstyle=sty, color=col, lw=1.1, linestyle=ls), zorder=4)
    txt(ax, (fx+tx)/2, y+0.13, label, size=6.8,
        color=BLUE if mtype == "sync" else DKGREY)


# ═══════════════════════════════════════════════════════════════
#  DIAGRAMAS GENERALES DEL SISTEMA (1-5)
# ═══════════════════════════════════════════════════════════════

def diag_casos_uso():
    fig, ax = plt.subplots(figsize=(13, 8))
    ax.set_xlim(0, 13); ax.set_ylim(0, 8); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6.5, 7.68, "Diagrama de Casos de Uso – Módulo ERP Gestión Financiera y Contable",
        size=10, bold=True, color=BLUE)
    sb = FancyBboxPatch((2.3, 0.5), 8.4, 6.8,
        boxstyle="square,pad=0.05", fc="#F5F8FF", ec=LBLUE, lw=1.8, zorder=1)
    ax.add_patch(sb)
    txt(ax, 6.5, 7.2, "Sistema ERP – Módulo de Gestión Financiera y Contable",
        size=8, color=LBLUE, bold=True)
    actor(ax, 0.9, 5.8, "Administrador\nRRHH")
    actor(ax, 0.9, 3.5, "Contador")
    actor(ax, 0.9, 1.4, "Gerente\nFinanciero")
    actor(ax, 12.1, 4.5, "Administrador\ndel Sistema")
    ucs = [
        (5.2, 6.4, "Registrar empleado", 0.9, 5.8),
        (5.2, 5.5, "Calcular planilla mensual", 0.9, 5.8),
        (5.2, 4.6, "Generar reporte de pago", 0.9, 5.8),
        (5.2, 3.5, "Registrar comprobante", 0.9, 3.5),
        (5.2, 2.5, "Generar Libro Compras/Ventas", 0.9, 3.5),
        (5.2, 1.5, "Aplicar normativa SUNAT", 0.9, 3.5),
        (8.9, 4.5, "Gestionar accesos", 12.1, 4.5),
        (8.9, 2.0, "Generar reporte financiero", 0.9, 1.4),
    ]
    for cx, cy, label, ax_x, ax_y in ucs:
        ellipse_uc(ax, cx, cy, label=label)
        dx = cx - 1.4 if ax_x < cx else cx + 1.4
        line(ax, ax_x, ax_y + 0.05, dx, cy, color=DKGREY, lw=1.0)
    line(ax, 0.9, 3.5, 8.9 - 1.4, 2.0, color=DKGREY, lw=1.0, ls="--")
    txt(ax, 6.5, 0.2, "→ sólida: asociación directa   - - →: asociación secundaria",
        size=6.5, color=DKGREY)
    save(fig, "1_casos_uso.png")

def diag_clases():
    fig, ax = plt.subplots(figsize=(16, 11))
    ax.set_xlim(0, 16); ax.set_ylim(0, 11); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 8, 10.75, "Diagrama de Clases – Módulo ERP Gestión Financiera y Contable",
        size=10, bold=True, color=BLUE)
    clases = [
        (0.2, 9.8, 3.5, "Usuario",
         ["- id: int", "- username: String", "- passwordHash: String", "- rol: String", "- activo: bool"],
         ["+ login()", "+ logout()", "+ verificarPermiso()"]),
        (4.0, 9.8, 3.5, "Empleado",
         ["- id: int", "- nombre: String", "- cargo: String", "- salarioBase: Decimal", "- tipoDescuento: String"],
         ["+ calcularSueldo()", "+ calcularDescuentos()", "+ obtenerBeneficios()"]),
        (7.9, 9.8, 3.5, "Planilla",
         ["- id: int", "- periodo: String", "- totalBruto: Decimal", "- totalDescuentos: Decimal", "- totalNeto: Decimal"],
         ["+ generar()", "+ exportarPDF()", "+ guardar()"]),
        (11.8, 9.8, 3.9, "DetallePlanilla",
         ["- idEmpleado: int", "- sueldo: Decimal", "- afp: Decimal", "- onp: Decimal", "- cts: Decimal"],
         ["+ calcular()"]),
        (0.2, 4.8, 3.5, "BaseDatos",
         ["- conexion: String", "- esquema: String"],
         ["+ ejecutarConsulta()", "+ guardarRegistro()", "+ iniciarTransaccion()", "+ confirmarTransaccion()"]),
        (4.0, 4.8, 3.5, "Comprobante",
         ["- id: int", "- tipo: String", "- fecha: Date", "- ruc: String", "- monto: Decimal", "- igv: Decimal"],
         ["+ registrar()", "+ validar()"]),
        (7.9, 4.8, 3.5, "LibroContable",
         ["- id: int", "- tipo: String", "- periodo: String", "- estado: String"],
         ["+ generar()", "+ exportar()", "+ validarSUNAT()"]),
        (11.8, 4.8, 3.9, "ReporteFinanciero",
         ["- id: int", "- tipo: String", "- fecha: Date", "- periodo: String"],
         ["+ generar()", "+ exportarPDF()", "+ exportarExcel()"]),
    ]
    bottoms, tops = {}, {}
    for x, yt, w, name, attrs, methods in clases:
        h = class_box(ax, x, yt, w, name, attrs, methods)
        bottoms[name] = yt - h; tops[name] = yt
    # Relaciones
    y1 = 9.8 - 1.3
    line(ax, 4.0+3.5, y1, 7.9, y1, color=DKGREY, lw=1.2)
    arrow(ax, 7.89, y1, 7.9, y1, color=DKGREY)
    txt(ax, 6.2, y1+0.14, "1..* genera", size=6.5, color=DKGREY)
    y2 = 9.8 - 1.7
    line(ax, 7.9+3.5, y2, 11.8, y2, color=DKGREY, lw=1.2)
    arrow(ax, 11.79, y2, 11.8, y2, color=DKGREY)
    txt(ax, 10.0, y2+0.14, "1 contiene N", size=6.5, color=DKGREY)
    y3 = 4.8 - 1.4
    line(ax, 4.0+3.5, y3, 7.9, y3, color=DKGREY, lw=1.2)
    arrow(ax, 7.89, y3, 7.9, y3, color=DKGREY)
    txt(ax, 6.2, y3+0.14, "N pertenece 1", size=6.5, color=DKGREY)
    xpl = 7.9+3.5/2; ypl = bottoms["Planilla"]
    xbd = 0.2+3.5/2; ybd = tops["BaseDatos"]
    line(ax, xpl, ypl, xpl, ypl-0.28, color=DKGREY, lw=0.9, ls="--")
    line(ax, xpl, ypl-0.28, xbd, ypl-0.28, color=DKGREY, lw=0.9, ls="--")
    line(ax, xbd, ypl-0.28, xbd, ybd, color=DKGREY, lw=0.9, ls="--")
    txt(ax, (xpl+xbd)/2, ypl-0.48, "usa PostgreSQL", size=6, color=DKGREY)
    line(ax, 7.9+3.5, 4.8-2.0, 11.8, 4.8-2.0, color=DKGREY, lw=0.9, ls="--")
    txt(ax, 10.0, 4.8-1.85, "genera", size=6.5, color=DKGREY)
    line(ax, 0.5, 0.5, 1.3, 0.5, color=DKGREY, lw=1.2)
    arrow(ax, 0.5, 0.5, 1.3, 0.5, color=DKGREY)
    txt(ax, 2.1, 0.5, "Asociación", size=7, color=DKGREY, ha="left")
    line(ax, 4.5, 0.5, 5.3, 0.5, color=DKGREY, lw=1.0, ls="--")
    txt(ax, 5.5, 0.5, "Dependencia", size=7, color=DKGREY, ha="left")
    save(fig, "2_clases.png")

def diag_secuencia():
    fig, ax = plt.subplots(figsize=(13, 9))
    ax.set_xlim(0, 13); ax.set_ylim(0, 9); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6.5, 8.75, "Diagrama de Secuencia – Cálculo de Planilla Mensual",
        size=10, bold=True, color=BLUE)
    parts = [(1.5, "Admin\nRRHH", LLBLUE), (4.0, "Interfaz", LLBLUE),
             (6.5, "Planilla", LLBLUE), (9.0, "BaseDatos", LLBLUE)]
    seq_setup(ax, parts)
    msgs = [
        (1.5, 4.0, 7.6, "1. seleccionarPeriodo(mes, año)", "sync"),
        (4.0, 6.5, 7.0, "2. calcularPlanilla(periodo)", "sync"),
        (6.5, 9.0, 6.4, "3. getEmpleadosActivos()", "sync"),
        (9.0, 6.5, 5.8, "   [lista empleados + salarios]", "return"),
        (6.5, 9.0, 5.2, "4. getDescuentos(tipo_afp_onp)", "sync"),
        (9.0, 6.5, 4.6, "   [porcentajes AFP/ONP]", "return"),
        (6.5, 6.5, 4.0, "5. ← calcularNeto(bruto,desc)", "self"),
        (6.5, 9.0, 3.4, "6. guardarPlanilla(result)", "sync"),
        (9.0, 6.5, 2.8, "   [OK – id_planilla]", "return"),
        (6.5, 4.0, 2.2, "7. planillaGenerada(result)", "return"),
        (4.0, 1.5, 1.6, "8. mostrarReporte(planilla)", "return"),
    ]
    for dm in msgs:
        fx, tx, my, label, mtype = dm
        if mtype == "self":
            r = FancyArrowPatch((fx, my+0.08), (fx+0.6, my+0.08),
                connectionstyle="arc3,rad=-0.5",
                arrowstyle="-|>", color=BLUE, lw=1.2, zorder=4)
            ax.add_patch(r)
            txt(ax, fx+0.8, my+0.15, label, size=6.8, ha="left", color=BLUE)
            continue
        seq_msg(ax, fx, tx, my, label, mtype)
    line(ax, 0.4, 0.22, 1.4, 0.22, color=BLACK, lw=1.2)
    txt(ax, 1.9, 0.22, "Síncr.", size=7, ha="left")
    line(ax, 3.5, 0.22, 4.5, 0.22, color=DKGREY, lw=1.2, ls="--")
    txt(ax, 5.0, 0.22, "Respuesta", size=7, ha="left")
    save(fig, "3_secuencia.png")

def diag_er():
    fig, ax = plt.subplots(figsize=(14, 9))
    ax.set_xlim(0, 14); ax.set_ylim(0, 9); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 7, 8.72, "Diagrama Entidad – Relaciones – Módulo Gestión Financiera y Contable",
        size=10, bold=True, color=BLUE)

    def entity(x, y, w, name, attrs):
        rect(ax, x, y, w, 0.40, fc=BLUE, ec=BLACK, lw=1.3)
        txt(ax, x+w/2, y+0.20, name, size=7.5, bold=True, color=WHITE)
        lh = 0.28
        for i, a in enumerate(attrs):
            fy = y - (i+1)*lh
            rect(ax, x, fy, w, lh, fc=LLBLUE if i%2==0 else WHITE, ec=BLACK, lw=0.7)
            txt(ax, x+0.08, fy+lh/2, a, size=6.5, ha="left")
        bot = y - len(attrs)*lh
        return (x+w/2, y+0.20, x+w/2, bot)

    e = {}
    e["E"] = entity(0.3, 7.8, 2.7, "EMPLEADO",
        ["PK id_empleado:INT","nombre:VARCHAR(100)","cargo:VARCHAR(80)",
         "salario_base:DECIMAL(10,2)","tipo_descuento:VARCHAR(10)","fecha_ingreso:DATE"])
    e["P"] = entity(3.9, 7.8, 2.7, "PLANILLA",
        ["PK id_planilla:INT","FK id_empleado:INT","periodo:VARCHAR(10)",
         "total_bruto:DECIMAL(10,2)","total_desc:DECIMAL(10,2)","total_neto:DECIMAL(10,2)"])
    e["D"] = entity(7.7, 7.8, 2.9, "DETALLE_PLANILLA",
        ["PK id_detalle:INT","FK id_planilla:INT","afp:DECIMAL(8,2)",
         "onp:DECIMAL(8,2)","cts:DECIMAL(8,2)","gratificacion:DECIMAL(8,2)"])
    e["C"] = entity(0.3, 3.6, 2.7, "COMPROBANTE",
        ["PK id_comprobante:INT","tipo:VARCHAR(20)","serie:VARCHAR(20)",
         "ruc:VARCHAR(11)","monto:DECIMAL(10,2)","igv:DECIMAL(10,2)","fecha:DATE"])
    e["L"] = entity(3.9, 3.6, 2.7, "LIBRO_CONTABLE",
        ["PK id_libro:INT","tipo:VARCHAR(20)","periodo:VARCHAR(10)",
         "fecha_gen:DATE","estado:VARCHAR(10)"])
    e["CL"]= entity(7.7, 3.6, 2.9, "COMPROBANTE_LIBRO",
        ["PK FK id_comprobante:INT","PK FK id_libro:INT","base_imponible:DECIMAL(10,2)"])
    e["U"] = entity(11.0, 7.8, 2.7, "USUARIO",
        ["PK id_usuario:INT","username:VARCHAR(50)","password_hash:VARCHAR(128)",
         "nombre_completo:VARCHAR(100)","id_rol:INT(FK)","activo:BOOLEAN"])
    e["R"] = entity(11.0, 3.6, 2.7, "ROL",
        ["PK id_rol:INT","nombre_rol:VARCHAR(30)","descripcion:VARCHAR(200)"])

    def rel(e1, e2, lbl="", c1="1", c2="N"):
        x1,y1 = e1
        x2,y2 = e2
        mx, my = (x1+x2)/2, (y1+y2)/2
        line(ax, x1, y1, x2, y2, color=DKGREY, lw=1.2)
        txt(ax, x1, y1+0.18, c1, size=7, color=BLUE, bold=True)
        txt(ax, x2, y2+0.18, c2, size=7, color=BLUE, bold=True)
        if lbl: txt(ax, mx, my+0.15, lbl, size=6.8, color=DKGREY)

    def side(ent, which):
        tx,ty,bx,by = ent
        if which=="r": return tx+1.35, ty
        if which=="l": return tx-1.35, ty
        if which=="b": return tx, by
        return tx, ty

    rel(side(e["E"],"r"), side(e["P"],"l"), "tiene", "1","N")
    rel(side(e["P"],"r"), side(e["D"],"l"), "contiene","1","N")
    rel(side(e["C"],"r"), side(e["L"],"l"), "incluye","1","N")
    rel(side(e["L"],"r"), side(e["CL"],"l"),"agrupa","1","N")
    rel(side(e["U"],"b"), side(e["R"],"t"), "tiene_rol","N","1")
    txt(ax, 7.0, 0.25, "PK = Clave Primaria  |  FK = Clave Foránea", size=7, color=DKGREY)
    save(fig, "4_entidad_relaciones.png")

def diag_objetos():
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 8); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 7, 7.72, "Diagrama de Objetos – Módulo Gestión Financiera y Contable",
        size=10, bold=True, color=BLUE)
    o_usr  = obj_box(ax, 0.2, 7.3, 3.1, "mariaL", "Usuario",
        ['username="mlopez"', 'rol="Contador"', 'activo=True'])
    o_emp  = obj_box(ax, 4.1, 7.3, 3.2, "emp001", "Empleado",
        ['nombre="María López"','cargo="Contadora"','salarioBase=2800.00','tipo="AFP"'])
    o_plan = obj_box(ax, 8.0, 7.3, 3.3, "plan_may26", "Planilla",
        ['periodo="2026-05"','totalBruto=2800.00','totalDescuento=364.00','totalNeto=2436.00'])
    o_det  = obj_box(ax, 8.0, 4.6, 3.3, "det001", "DetallePlanilla",
        ['afp=280.00','onp=0.00','cts=56.00','gratificacion=28.00'])
    o_comp = obj_box(ax, 0.2, 4.0, 3.1, "comp001", "Comprobante",
        ['tipo="Factura"','ruc="20123456789"','monto=1180.00','igv=180.00'])
    o_lib  = obj_box(ax, 4.1, 4.0, 3.2, "libroVentas_may26", "LibroContable",
        ['tipo="Ventas"','periodo="2026-05"','estado="Validado"'])
    o_bd   = obj_box(ax, 4.1, 1.6, 3.2, "db", "BaseDatos",
        ['conexion="postgresql://..."','esquema="erp_financiero"'])
    def lnk(o1, s1, o2, s2, lbl=""):
        pts = {0:o1[0],1:o1[1],2:o1[2],3:o1[3],4:o1[4],5:o1[5],6:o1[6],7:o1[7]}
        sides = {"top":(o1[0],o1[1]),"bot":(o1[2],o1[3]),"l":(o1[4],o1[5]),"r":(o1[6],o1[7])}
        sides2= {"top":(o2[0],o2[1]),"bot":(o2[2],o2[3]),"l":(o2[4],o2[5]),"r":(o2[6],o2[7])}
        x1,y1 = sides[s1]; x2,y2 = sides2[s2]
        line(ax,x1,y1,x2,y2,color=DKGREY,lw=1.2)
        if lbl: txt(ax,(x1+x2)/2,(y1+y2)/2+0.14,lbl,size=6.8,color=DKGREY)
    lnk(o_usr, "r", o_emp, "l", "gestiona")
    lnk(o_emp, "r", o_plan, "l", "genera")
    lnk(o_plan,"bot",o_det, "top","contiene")
    lnk(o_comp,"r", o_lib, "l", "pertenece a")
    lnk(o_plan,"bot",o_bd, "top","guarda en")
    lnk(o_lib, "bot",o_bd, "top","persiste en")
    txt(ax, 7, 0.2, "→ líneas muestran relaciones entre instancias de objetos", size=7, color=DKGREY)
    save(fig, "5_objetos.png")


# ═══════════════════════════════════════════════════════════════
#  DIAGRAMAS – ALVIS DANIVAL QUISPE HUAYTA (Sprint – Analista)
# ═══════════════════════════════════════════════════════════════

def alvis_casos_uso():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0,12); ax.set_ylim(0,8); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6, 7.72, "Diagrama de Casos de Uso – Sprint / Analista de Requisitos",
        size=10, bold=True, color=BLUE)
    txt(ax, 6, 7.38, "Alvis Danival Quispe Huayta", size=8.5, color=LBLUE)
    sb = FancyBboxPatch((2.0, 0.4), 8.2, 6.7,
        boxstyle="square,pad=0.05", fc="#F5F8FF", ec=LBLUE, lw=1.8, zorder=1)
    ax.add_patch(sb)
    txt(ax, 6.1, 7.05, "Sistema de Gestión de Requisitos – Sprint 0", size=8, color=LBLUE, bold=True)
    actor(ax, 0.8, 5.5, "Analista\nRequisitos")
    actor(ax, 0.8, 2.5, "Product\nOwner")
    actor(ax, 11.2, 4.0, "Equipo\nDesarrollo")
    ucs = [
        (5.8, 6.3, "Levantar requisitos\nde negocio", 0.8, 5.5),
        (5.8, 5.2, "Redactar historias\nde usuario", 0.8, 5.5),
        (5.8, 4.1, "Definir criterios\nde aceptación", 0.8, 5.5),
        (5.8, 3.0, "Gestionar backlog\ndel producto", 0.8, 2.5),
        (5.8, 2.0, "Planificar Sprint 0", 0.8, 2.5),
        (8.6, 4.5, "Revisar y validar\nrequisitos", 11.2, 4.0),
        (8.6, 2.8, "Priorizar\nhistorias", 11.2, 4.0),
    ]
    for cx, cy, label, ax_x, ax_y in ucs:
        ellipse_uc(ax, cx, cy, rx=1.3, ry=0.42, label=label, lsize=6.8)
        dx = cx - 1.3 if ax_x < cx else cx + 1.3
        line(ax, ax_x, ax_y+0.05, dx, cy, color=DKGREY, lw=1.0)
    save(fig, "alvis_1_casos_uso.png")

def alvis_clases():
    fig, ax = plt.subplots(figsize=(14, 9))
    ax.set_xlim(0,14); ax.set_ylim(0,9); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 7, 8.72, "Diagrama de Clases – Artefactos Sprint y Análisis de Requisitos",
        size=10, bold=True, color=BLUE)
    txt(ax, 7, 8.40, "Alvis Danival Quispe Huayta", size=8.5, color=LBLUE)
    clases = [
        (0.3, 8.1, 3.2, "Historia",
         ["- id: String", "- titulo: String", "- descripcion: String", "- prioridad: int", "- estado: String"],
         ["+ estimar()", "+ aceptar()", "+ rechazar()"]),
        (4.0, 8.1, 3.2, "Backlog",
         ["- id: String", "- sprint: int", "- items: List<Historia>"],
         ["+ agregar(h: Historia)", "+ priorizar()", "+ filtrarPorSprint()"]),
        (8.0, 8.1, 3.2, "Sprint",
         ["- numero: int", "- fechaInicio: Date", "- fechaFin: Date", "- objetivo: String"],
         ["+ planificar()", "+ iniciar()", "+ revisar()", "+ cerrar()"]),
        (11.5, 8.1, 2.2, "Rol",
         ["- nombre: String", "- descripcion: String"],
         ["+ getPermisos()"]),
        (0.3, 4.0, 3.2, "CriterioAceptacion",
         ["- id: String", "- descripcion: String", "- aprobado: bool"],
         ["+ validar()", "+ aprobar()"]),
        (4.0, 4.0, 3.2, "Entrevista",
         ["- fecha: Date", "- entrevistado: String", "- notas: String"],
         ["+ registrar()", "+ exportar()"]),
        (8.0, 4.0, 3.2, "Requisito",
         ["- id: String", "- tipo: String", "- descripcion: String", "- historia: Historia"],
         ["+ redactar()", "+ validar()"]),
        (11.5, 4.0, 2.2, "Actor",
         ["- nombre: String", "- rol: String"],
         ["+ getHistorias()"]),
    ]
    for x, yt, w, name, attrs, methods in clases:
        class_box(ax, x, yt, w, name, attrs, methods)
    y1 = 8.1 - 1.2
    line(ax, 3.5, y1, 4.0, y1, color=DKGREY, lw=1.2)
    arrow(ax, 3.49, y1, 4.0, y1, color=DKGREY)
    txt(ax, 3.75, y1+0.14, "N", size=7, color=DKGREY)
    line(ax, 7.2, y1, 8.0, y1, color=DKGREY, lw=1.2)
    arrow(ax, 7.19, y1, 8.0, y1, color=DKGREY)
    y2 = 4.0 - 1.0
    line(ax, 3.5, y2, 4.0, y2, color=DKGREY, lw=0.9, ls="--")
    txt(ax, 7, 0.3, "→ Asociación   -->  Dependencia   ◆  Composición", size=7, color=DKGREY)
    save(fig, "alvis_2_clases.png")

def alvis_secuencia():
    fig, ax = plt.subplots(figsize=(13, 9))
    ax.set_xlim(0,13); ax.set_ylim(0,9); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6.5, 8.75, "Diagrama de Secuencia – Proceso de Levantamiento de Requisitos",
        size=10, bold=True, color=BLUE)
    txt(ax, 6.5, 8.42, "Alvis Danival Quispe Huayta", size=8.5, color=LBLUE)
    parts = [
        (1.2, "Analista\nRequisitos", LLBLUE),
        (3.5, "Entrevistado\n(Stakeholder)", LLBLUE),
        (6.0, "Backlog\nManager", LLBLUE),
        (8.5, "Equipo\nDesarrollo", LLBLUE),
        (11.0, "Product\nOwner", LLBLUE),
    ]
    seq_setup(ax, parts, top_y=8.05, bot_y=0.4)
    msgs = [
        (1.2, 3.5, 7.4, "1. solicitarEntrevista(fecha)", "sync"),
        (3.5, 1.2, 6.8, "   [confirmar(fecha)]", "return"),
        (1.2, 3.5, 6.2, "2. realizarEntrevista(preguntas)", "sync"),
        (3.5, 1.2, 5.6, "   [respuestas + notas]", "return"),
        (1.2, 6.0, 5.0, "3. redactarHistoria(datos)", "sync"),
        (6.0, 1.2, 4.4, "   [historia_borrador]", "return"),
        (1.2, 8.5, 3.8, "4. estimarEsfuerzo(historia)", "sync"),
        (8.5, 1.2, 3.2, "   [puntos_historia]", "return"),
        (1.2, 11.0,2.6, "5. validarRequisito(historia)", "sync"),
        (11.0,1.2, 2.0, "   [aprobado/rechazado]", "return"),
        (1.2, 6.0, 1.4, "6. agregarAlBacklog(historia_aprobada)", "sync"),
    ]
    for fx, tx, my, label, mtype in msgs:
        if mtype == "self":
            continue
        seq_msg(ax, fx, tx, my, label, mtype)
    save(fig, "alvis_3_secuencia.png")

def alvis_objetos():
    fig, ax = plt.subplots(figsize=(13, 8))
    ax.set_xlim(0,13); ax.set_ylim(0,8); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6.5, 7.72, "Diagrama de Objetos – Instancias del Sprint 0",
        size=10, bold=True, color=BLUE)
    txt(ax, 6.5, 7.40, "Alvis Danival Quispe Huayta", size=8.5, color=LBLUE)
    o1 = obj_box(ax, 0.3, 7.1, 3.2, "sprint0", "Sprint",
        ['numero=0','fechaInicio="2026-05-01"','objetivo="Análisis"'])
    o2 = obj_box(ax, 4.3, 7.1, 3.3, "backlog01", "Backlog",
        ['id="BL-001"','sprint=0','totalItems=12'])
    o3 = obj_box(ax, 8.3, 7.1, 3.2, "h01", "Historia",
        ['id="HU-001"','titulo="Calcular planilla"','prioridad=1','estado="Aprobada"'])
    o4 = obj_box(ax, 0.3, 4.0, 3.2, "ca01", "CriterioAceptacion",
        ['id="CA-001"','desc="Cálculo AFP≤30s"','aprobado=True'])
    o5 = obj_box(ax, 4.3, 4.0, 3.3, "entrev01", "Entrevista",
        ['fecha="2026-05-10"','entrevistado="Jefe RRHH"','notas="14 ítems"'])
    o6 = obj_box(ax, 8.3, 4.0, 3.2, "req01", "Requisito",
        ['id="RF-002"','tipo="Funcional"','desc="Calc.Planilla"'])
    def lnk(o1, s1, o2, s2, lbl=""):
        pts = {"top":(o1[0],o1[1]),"bot":(o1[2],o1[3]),"l":(o1[4],o1[5]),"r":(o1[6],o1[7])}
        pts2= {"top":(o2[0],o2[1]),"bot":(o2[2],o2[3]),"l":(o2[4],o2[5]),"r":(o2[6],o2[7])}
        x1,y1=pts[s1]; x2,y2=pts2[s2]
        line(ax,x1,y1,x2,y2,color=DKGREY,lw=1.1)
        if lbl: txt(ax,(x1+x2)/2,(y1+y2)/2+0.13,lbl,size=6.8,color=DKGREY)
    lnk(o1,"r",o2,"l","pertenece a")
    lnk(o2,"r",o3,"l","contiene")
    lnk(o3,"bot",o4,"top","tiene criterio")
    lnk(o5,"r",o3,"l","origina")
    lnk(o3,"bot",o6,"top","define")
    save(fig, "alvis_4_objetos.png")

def alvis_actividad():
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 5, 9.72, "Diagrama de Actividad – Proceso Sprint 0 (Análisis)",
        size=10, bold=True, color=BLUE)
    txt(ax, 5, 9.40, "Alvis Danival Quispe Huayta", size=8.5, color=LBLUE)
    def act_box(x,y,w,h,label,fc=LLBLUE,ec=LBLUE):
        rect(ax,x,y,w,h,fc=fc,ec=ec,lw=1.3)
        txt(ax,x+w/2,y+h/2,label,size=8,color=BLUE)
    def dia(cx,cy,r=0.22,label=""):
        diamond = plt.Polygon([[cx,cy+r],[cx+r,cy],[cx,cy-r],[cx-r,cy]],
            fc="white",ec=LBLUE,lw=1.3,zorder=3)
        ax.add_patch(diamond)
        if label: txt(ax,cx+r+0.1,cy,label,size=7,ha="left",color=DKGREY)
    # Inicio
    start = plt.Circle((5,9.1),0.18,fc=BLUE,ec=BLUE,zorder=4)
    ax.add_patch(start)
    act_box(3.5,8.2,3.0,0.55,"Identificar Stakeholders")
    act_box(3.5,7.3,3.0,0.55,"Realizar Entrevistas")
    act_box(3.5,6.4,3.0,0.55,"Analizar Procesos de Negocio")
    act_box(3.5,5.5,3.0,0.55,"Redactar Historias de Usuario")
    dia(5,4.8,0.22,"¿Requis. completo?")
    act_box(3.5,3.9,3.0,0.55,"Revisar con Equipo")
    act_box(3.5,3.0,3.0,0.55,"Agregar al Backlog")
    act_box(3.5,2.1,3.0,0.55,"Priorizar Backlog")
    act_box(3.5,1.2,3.0,0.55,"Planificar Sprint 0")
    end_outer = plt.Circle((5,0.45),0.25,fc="white",ec=BLUE,lw=2,zorder=4)
    end_inner = plt.Circle((5,0.45),0.16,fc=BLUE,ec=BLUE,zorder=5)
    ax.add_patch(end_outer); ax.add_patch(end_inner)
    ys = [9.1,8.75,8.2,7.85,7.3,6.95,6.4,6.05,5.5,5.02,4.58,3.9,3.55,3.0,2.65,2.1,1.75,1.2,0.70]
    xs = [5]*len(ys)
    for i in range(len(ys)-1):
        arrow(ax,xs[i],ys[i],xs[i],ys[i+1],color=DKGREY,lw=1.1)
    # No branch en decision
    line(ax,5.22,4.8,7.5,4.8,color=DKGREY,lw=1.0)
    line(ax,7.5,4.8,7.5,5.75,color=DKGREY,lw=1.0)
    arrow(ax,7.5,5.75,6.5,5.75,color=DKGREY,lw=1.0)
    txt(ax,5.5,4.94,"No",size=7,color=DKGREY,ha="left")
    txt(ax,4.78,4.62,"Sí",size=7,color=DKGREY)
    save(fig, "alvis_5_actividad.png")


# ═══════════════════════════════════════════════════════════════
#  DIAGRAMAS – ELIAS RONALD TICONA CALLATA (Backend)
# ═══════════════════════════════════════════════════════════════

def elias_casos_uso():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0,12); ax.set_ylim(0,8); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6, 7.72, "Diagrama de Casos de Uso – Capa Backend y Lógica de Negocio",
        size=10, bold=True, color=BLUE)
    txt(ax, 6, 7.40, "Elias Ronald Ticona Callata", size=8.5, color=LBLUE)
    sb = FancyBboxPatch((1.8,0.4),8.4,6.7,boxstyle="square,pad=0.05",
        fc="#F5F8FF",ec=LBLUE,lw=1.8,zorder=1)
    ax.add_patch(sb)
    txt(ax, 6,7.06,"Sistema ERP – API Backend (.NET Core / C#)",size=8,color=LBLUE,bold=True)
    actor(ax, 0.8, 5.8, "Desarrollador\nBackend")
    actor(ax, 0.8, 2.5, "API\nCliente")
    actor(ax, 11.2,4.0, "Base\nDatos")
    ucs = [
        (5.5,6.4,"Implementar autenticación\nJWT",0.8,5.8),
        (5.5,5.3,"Gestionar endpoints\nRESTful",0.8,5.8),
        (5.5,4.2,"Implementar lógica\nde planillas",0.8,5.8),
        (5.5,3.1,"Implementar módulo\ncontable SUNAT",0.8,2.5),
        (5.5,2.0,"Generar reportes\nPDF/Excel",0.8,2.5),
        (8.8,4.6,"Ejecutar stored\nprocedures",11.2,4.0),
        (8.8,3.0,"Gestionar transacciones\nBD",11.2,4.0),
    ]
    for cx, cy, label, ax_x, ax_y in ucs:
        ellipse_uc(ax, cx, cy, rx=1.35, ry=0.42, label=label, lsize=6.8)
        dx = cx-1.35 if ax_x < cx else cx+1.35
        line(ax, ax_x, ax_y+0.05, dx, cy, color=DKGREY, lw=1.0)
    save(fig, "elias_1_casos_uso.png")

def elias_clases():
    fig, ax = plt.subplots(figsize=(15, 10))
    ax.set_xlim(0,15); ax.set_ylim(0,10); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 7.5, 9.72, "Diagrama de Clases – Arquitectura Backend ASP.NET Core",
        size=10, bold=True, color=BLUE)
    txt(ax, 7.5, 9.40, "Elias Ronald Ticona Callata", size=8.5, color=LBLUE)
    clases = [
        (0.2,9.0,3.4,"PlanillaController",
         ["- _service: IPlanillaService","- _logger: ILogger"],
         ["+ CalcularPlanilla(req)","+ GetPlanilla(id)","+ ListarPlanillas(periodo)"]),
        (4.2,9.0,3.4,"PlanillaService",
         ["- _repo: IPlanillaRepository","- _empRepo: IEmpleadoRepository"],
         ["+ Calcular(periodo)","+ GenerarPDF(id)","+ ExportarExcel(id)"]),
        (8.2,9.0,3.3,"PlanillaRepository",
         ["- _context: ErpDbContext"],
         ["+ GetByPeriodo(p)","+ Save(planilla)","+ GetDetalle(id)"]),
        (11.7,9.0,3.0,"Planilla",
         ["+ Id: int","+ Periodo: string","+ TotalBruto: decimal","+ TotalNeto: decimal"],
         ["+ Calcular()","+ Validar()"]),
        (0.2,4.5,3.4,"AuthController",
         ["- _authService: IAuthService"],
         ["+ Login(req)","+ Refresh(token)","+ Logout()"]),
        (4.2,4.5,3.4,"AuthService",
         ["- _jwtHelper: JwtHelper","- _userRepo: IUserRepository"],
         ["+ Authenticate(u,p)","+ GenerateJWT()","+ ValidateToken()"]),
        (8.2,4.5,3.3,"JwtHelper",
         ["- _secretKey: string","- _expiry: int"],
         ["+ Generate(claims)","+ Validate(token)","+ Refresh(token)"]),
        (11.7,4.5,3.0,"ErpDbContext",
         ["+ Planillas: DbSet","+ Empleados: DbSet","+ Comprobantes: DbSet"],
         ["+ SaveChangesAsync()","+ BeginTransaction()"]),
    ]
    for x,yt,w,name,attrs,methods in clases:
        class_box(ax,x,yt,w,name,attrs,methods)
    arrow(ax,3.6,8.55,4.2,8.55,color=DKGREY)
    txt(ax,3.9,8.7,"usa",size=6.5,color=DKGREY)
    arrow(ax,7.6,8.55,8.2,8.55,color=DKGREY)
    txt(ax,7.9,8.7,"usa",size=6.5,color=DKGREY)
    arrow(ax,3.6,4.1,4.2,4.1,color=DKGREY)
    arrow(ax,7.6,4.1,8.2,4.1,color=DKGREY)
    line(ax,9.85,8.1,9.85,4.95,color=DKGREY,lw=0.9,ls="--")
    txt(ax,10.0,6.5,"EF Core ORM",size=6.5,color=DKGREY,ha="left")
    txt(ax,7.5,0.3,"→ Asociación   -- -- → Dependencia   Patrones: Repository + CQRS", size=7,color=DKGREY)
    save(fig, "elias_2_clases.png")

def elias_secuencia():
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 7, 9.72, "Diagrama de Secuencia – Autenticación JWT y Cálculo de Planilla",
        size=10, bold=True, color=BLUE)
    txt(ax, 7, 9.40, "Elias Ronald Ticona Callata", size=8.5, color=LBLUE)
    parts = [
        (1.2,"Cliente\nWPF",LLBLUE),(3.5,"Auth\nController",LLBLUE),
        (5.8,"Auth\nService",LLBLUE),(8.1,"Planilla\nController",LLBLUE),
        (10.4,"Planilla\nService",LLBLUE),(12.5,"BD\nPostgreSQL",LLBLUE),
    ]
    seq_setup(ax, parts, top_y=9.05, bot_y=0.4)
    msgs = [
        (1.2,3.5,8.4,"1. POST /auth/login {user,pass}","sync"),
        (3.5,5.8,7.8,"2. authenticate(user,pass)","sync"),
        (5.8,12.5,7.2,"3. SELECT usuario WHERE username=?","sync"),
        (12.5,5.8,6.6,"   [usuario+hash]","return"),
        (5.8,3.5,6.0,"4. generateJWT(claims)","return"),
        (3.5,1.2,5.4,"   [200 OK {access_token}]","return"),
        (1.2,8.1,4.8,"5. GET /planilla/calcular?periodo=2026-05","sync"),
        (8.1,10.4,4.2,"6. calcular(periodo)","sync"),
        (10.4,12.5,3.6,"7. sp_calcular_planilla(periodo)","sync"),
        (12.5,10.4,3.0,"   [resultados planilla]","return"),
        (10.4,8.1,2.4,"8. planilla_result","return"),
        (8.1,1.2,1.8,"   [200 OK planilla_JSON]","return"),
    ]
    for fx,tx,my,label,mtype in msgs:
        seq_msg(ax,fx,tx,my,label,mtype)
    save(fig, "elias_3_secuencia.png")

def elias_objetos():
    fig, ax = plt.subplots(figsize=(13, 8))
    ax.set_xlim(0,13); ax.set_ylim(0,8); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6.5, 7.72, "Diagrama de Objetos – Instancias del Backend en Ejecución",
        size=10, bold=True, color=BLUE)
    txt(ax, 6.5, 7.40, "Elias Ronald Ticona Callata", size=8.5, color=LBLUE)
    o1 = obj_box(ax, 0.2, 7.1, 3.5, "planCtrl", "PlanillaController",
        ['_service=planSvc01','_logger=logger01'])
    o2 = obj_box(ax, 4.5, 7.1, 3.5, "planSvc01", "PlanillaService",
        ['_repo=planRepo01','periodo="2026-05"'])
    o3 = obj_box(ax, 8.8, 7.1, 3.5, "planRepo01", "PlanillaRepository",
        ['_context=dbCtx01','sql=sp_calcular_planilla'])
    o4 = obj_box(ax, 0.2, 3.8, 3.5, "authCtrl", "AuthController",
        ['_service=authSvc01'])
    o5 = obj_box(ax, 4.5, 3.8, 3.5, "authSvc01", "AuthService",
        ['_jwtHelper=jwtHlp01','expiry=3600'])
    o6 = obj_box(ax, 8.8, 3.8, 3.5, "dbCtx01", "ErpDbContext",
        ['connStr="postgresql://..."','schema="erp_financiero"'])
    def lnk2(o1, s1, o2, s2, lbl=""):
        pts = {"top":(o1[0],o1[1]),"bot":(o1[2],o1[3]),"l":(o1[4],o1[5]),"r":(o1[6],o1[7])}
        pts2= {"top":(o2[0],o2[1]),"bot":(o2[2],o2[3]),"l":(o2[4],o2[5]),"r":(o2[6],o2[7])}
        x1,y1=pts[s1]; x2,y2=pts2[s2]
        line(ax,x1,y1,x2,y2,color=DKGREY,lw=1.1)
        if lbl: txt(ax,(x1+x2)/2,(y1+y2)/2+0.13,lbl,size=6.8,color=DKGREY)
    lnk2(o1,"r",o2,"l","usa →")
    lnk2(o2,"r",o3,"l","usa →")
    lnk2(o4,"r",o5,"l","usa →")
    lnk2(o3,"bot",o6,"top","conecta")
    lnk2(o5,"r",o6,"l","verifica")
    save(fig, "elias_4_objetos.png")

def elias_componentes():
    fig, ax = plt.subplots(figsize=(13, 9))
    ax.set_xlim(0,13); ax.set_ylim(0,9); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6.5, 8.72, "Diagrama de Componentes – Arquitectura Backend ERP",
        size=10, bold=True, color=BLUE)
    txt(ax, 6.5, 8.40, "Elias Ronald Ticona Callata", size=8.5, color=LBLUE)
    def comp_box(x,y,w,h,name,sub="",fc=LLBLUE,ec=LBLUE):
        rect(ax,x,y,w,h,fc=fc,ec=ec,lw=1.5)
        rect(ax,x+w-0.45,y+h/2-0.1,0.35,0.2,fc=WHITE,ec=ec,lw=1.0)
        rect(ax,x+w-0.45,y+h/2+0.1,0.35,0.2,fc=WHITE,ec=ec,lw=1.0)
        txt(ax,x+w/2-0.2,y+h/2+0.08,name,size=8.5,bold=True,color=BLUE)
        if sub: txt(ax,x+w/2-0.2,y+h/2-0.18,sub,size=7,color=DKGREY)
    comp_box(4.5,7.5,4.0,0.8,"API Gateway","ASP.NET Core 8")
    comp_box(0.5,5.8,3.5,0.7,"AuthModule","JWT + BCrypt")
    comp_box(4.5,5.8,3.5,0.7,"PlanillaModule","Business Logic")
    comp_box(8.5,5.8,3.5,0.7,"ContableModule","SUNAT Rules")
    comp_box(0.5,4.0,3.5,0.7,"ReporteModule","PDF + Excel")
    comp_box(4.5,4.0,3.5,0.7,"EF Core ORM","Repository Pattern")
    comp_box(8.5,4.0,3.5,0.7,"NotifService","Email + Logs")
    comp_box(3.5,2.2,6.0,0.8,"PostgreSQL 16","Stored Procedures + PL/pgSQL",fc="#E8F5E9",ec=GREEN)
    comp_box(0.5,2.2,2.5,0.8,"Redis Cache","Session + Rate Limit",fc=LORANGE,ec=ORANGE)
    arrow(ax,6.5,7.5,2.25,6.5,color=DKGREY,lw=1.1)
    arrow(ax,6.5,7.5,6.25,6.5,color=DKGREY,lw=1.1)
    arrow(ax,6.5,7.5,10.25,6.5,color=DKGREY,lw=1.1)
    arrow(ax,2.25,5.8,2.25,4.7,color=DKGREY,lw=1.1)
    arrow(ax,6.25,5.8,6.25,4.7,color=DKGREY,lw=1.1)
    arrow(ax,10.25,5.8,10.25,4.7,color=DKGREY,lw=1.1)
    arrow(ax,6.25,4.0,6.5,3.0,color=DKGREY,lw=1.1)
    txt(ax,6.5,0.3,"Arquitectura: API → Módulos → ORM → PostgreSQL + Redis",size=7.5,color=DKGREY)
    save(fig, "elias_5_componentes.png")


# ═══════════════════════════════════════════════════════════════
#  DIAGRAMAS – LUIS FERNANDO CUTIRI VILCA (Frontend)
# ═══════════════════════════════════════════════════════════════

def luis_casos_uso():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0,12); ax.set_ylim(0,8); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6, 7.72, "Diagrama de Casos de Uso – Interfaz de Usuario (WPF)",
        size=10, bold=True, color=BLUE)
    txt(ax, 6, 7.40, "Luis Fernando Cutiri Vilca", size=8.5, color=LBLUE)
    sb = FancyBboxPatch((1.8,0.4),8.4,6.7,boxstyle="square,pad=0.05",
        fc="#F5F8FF",ec=LBLUE,lw=1.8,zorder=1)
    ax.add_patch(sb)
    txt(ax,6,7.06,"Sistema ERP – Interfaz WPF (Frontend)",size=8,color=LBLUE,bold=True)
    actor(ax, 0.8, 5.5, "Usuario\nFinal")
    actor(ax, 0.8, 2.5, "Administrador\nSistema")
    actor(ax, 11.2,4.0, "Backend\nAPI")
    ucs = [
        (5.5,6.4,"Navegar entre\nmódulos",0.8,5.5),
        (5.5,5.3,"Completar formularios\nde datos",0.8,5.5),
        (5.5,4.2,"Visualizar reportes\ny dashboards",0.8,5.5),
        (5.5,3.1,"Exportar PDF\ny Excel",0.8,5.5),
        (5.5,2.0,"Gestionar perfiles\nde usuario",0.8,2.5),
        (8.8,5.0,"Consumir API\nRESTful",11.2,4.0),
        (8.8,3.2,"Sincronizar datos\nen tiempo real",11.2,4.0),
    ]
    for cx,cy,label,ax_x,ax_y in ucs:
        ellipse_uc(ax,cx,cy,rx=1.35,ry=0.42,label=label,lsize=6.8)
        dx = cx-1.35 if ax_x < cx else cx+1.35
        line(ax,ax_x,ax_y+0.05,dx,cy,color=DKGREY,lw=1.0)
    save(fig, "luis_1_casos_uso.png")

def luis_clases():
    fig, ax = plt.subplots(figsize=(15, 10))
    ax.set_xlim(0,15); ax.set_ylim(0,10); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 7.5, 9.72, "Diagrama de Clases – Patrón MVVM en WPF",
        size=10, bold=True, color=BLUE)
    txt(ax, 7.5, 9.40, "Luis Fernando Cutiri Vilca", size=8.5, color=LBLUE)
    clases = [
        (0.2,9.0,3.4,"MainWindow",
         ["- ViewModel: MainVM","- NavFrame: Frame"],
         ["+ InitializeComponent()","+ Navigate(page)","+ ShowNotification()"]),
        (4.2,9.0,3.4,"PlanillaViewModel",
         ["+ Empleados: ObservableCollection","+ PeriodoSelec: string","+ TotalNeto: decimal"],
         ["+ LoadEmpleados()","+ CalcularPlanilla()","+ ExportarPDF()"]),
        (8.2,9.0,3.3,"PlanillaView",
         ["- ViewModel: PlanillaVM","- DataGrid: DataGrid"],
         ["+ InitializeComponent()","+ BindData()","+ OnExport_Click()"]),
        (11.7,9.0,3.0,"ICommand",
         ["+ CanExecute(param): bool","+ Execute(param): void"],
         ["+ RaiseCanExecuteChanged()"]),
        (0.2,4.5,3.4,"EmpleadoViewModel",
         ["+ Nombre: string","+ Cargo: string","+ SalarioBase: decimal"],
         ["+ Save()","+ Delete()","+ Validate()"]),
        (4.2,4.5,3.4,"NavigationService",
         ["- _frame: Frame","- _history: Stack"],
         ["+ Navigate(page)","+ GoBack()","+ GetCurrent()"]),
        (8.2,4.5,3.3,"ApiClient",
         ["- _baseUrl: string","- _token: string"],
         ["+ Get<T>(endpoint)","+ Post<T>(endpoint,data)","+ SetAuthHeader(token)"]),
        (11.7,4.5,3.0,"DialogService",
         ["- _owner: Window"],
         ["+ ShowMessage(msg)","+ ShowError(err)","+ Confirm(msg): bool"]),
    ]
    for x,yt,w,name,attrs,methods in clases:
        class_box(ax,x,yt,w,name,attrs,methods)
    arrow(ax,3.6,8.55,4.2,8.55,color=DKGREY); txt(ax,3.9,8.7,"VM",size=6,color=DKGREY)
    arrow(ax,7.6,8.55,8.2,8.55,color=DKGREY); txt(ax,7.9,8.7,"View",size=6,color=DKGREY)
    line(ax,7.5,8.1,7.5,4.95,color=DKGREY,lw=0.9,ls="--")
    txt(ax,7.5,0.3,"Patrón MVVM: View ↔ ViewModel ↔ Model (via ApiClient)",size=7.5,color=DKGREY)
    save(fig, "luis_2_clases.png")

def luis_secuencia():
    fig, ax = plt.subplots(figsize=(14, 9))
    ax.set_xlim(0,14); ax.set_ylim(0,9); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 7, 8.75, "Diagrama de Secuencia – Flujo de Pantallas: Cálculo de Planilla",
        size=10, bold=True, color=BLUE)
    txt(ax, 7, 8.42, "Luis Fernando Cutiri Vilca", size=8.5, color=LBLUE)
    parts = [
        (1.2,"Usuario",LLBLUE),(3.5,"MainWindow",LLBLUE),
        (5.8,"PlanillaView",LLBLUE),(8.0,"PlanillaVM",LLBLUE),
        (10.3,"ApiClient",LLBLUE),(12.5,"Backend\nAPI",LLBLUE),
    ]
    seq_setup(ax, parts, top_y=8.1, bot_y=0.4)
    msgs = [
        (1.2,3.5,7.4,"1. clickModuloPlanilla()","sync"),
        (3.5,5.8,6.8,"2. Navigate(PlanillaPage)","sync"),
        (5.8,8.0,6.2,"3. LoadData()","sync"),
        (8.0,10.3,5.6,"4. GET /empleados/activos","sync"),
        (10.3,12.5,5.0,"5. {auth_token}","sync"),
        (12.5,10.3,4.4,"   [200 {empleados[]}]","return"),
        (10.3,8.0,3.8,"   [empleados]","return"),
        (8.0,5.8,3.2,"6. RefreshGrid(empleados)","return"),
        (1.2,5.8,2.6,"7. selectPeriodo + clickCalcular()","sync"),
        (5.8,8.0,2.0,"8. CalcularPlanilla(periodo)","sync"),
        (8.0,12.5,1.4,"9. POST /planilla/calcular","sync"),
    ]
    for fx,tx,my,label,mtype in msgs:
        seq_msg(ax,fx,tx,my,label,mtype)
    save(fig, "luis_3_secuencia.png")

def luis_objetos():
    fig, ax = plt.subplots(figsize=(13, 8))
    ax.set_xlim(0,13); ax.set_ylim(0,8); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6.5, 7.72, "Diagrama de Objetos – Instancias WPF en Tiempo de Ejecución",
        size=10, bold=True, color=BLUE)
    txt(ax, 6.5, 7.40, "Luis Fernando Cutiri Vilca", size=8.5, color=LBLUE)
    o1 = obj_box(ax,0.2,7.1,3.2,"mainWin","MainWindow",
        ['Title="ERP Financiero"','Width=1280','Height=720'])
    o2 = obj_box(ax,4.2,7.1,3.3,"planVM","PlanillaViewModel",
        ['Periodo="2026-05"','TotalNeto=2436.00','IsLoading=False'])
    o3 = obj_box(ax,8.3,7.1,3.2,"planView","PlanillaView",
        ['DataContext=planVM','RowCount=25'])
    o4 = obj_box(ax,0.2,3.9,3.2,"navSvc","NavigationService",
        ['CurrentPage="PlanillaView"','HistoryDepth=3'])
    o5 = obj_box(ax,4.2,3.9,3.3,"apiClient","ApiClient",
        ['BaseUrl="https://api.erp"','Token="eyJhbGci..."'])
    o6 = obj_box(ax,8.3,3.9,3.2,"dlgSvc","DialogService",
        ['Owner=mainWin','LastMsg=""'])
    def lnk3(o1, s1, o2, s2, lbl=""):
        pts ={"top":(o1[0],o1[1]),"bot":(o1[2],o1[3]),"l":(o1[4],o1[5]),"r":(o1[6],o1[7])}
        pts2={"top":(o2[0],o2[1]),"bot":(o2[2],o2[3]),"l":(o2[4],o2[5]),"r":(o2[6],o2[7])}
        x1,y1=pts[s1]; x2,y2=pts2[s2]
        line(ax,x1,y1,x2,y2,color=DKGREY,lw=1.1)
        if lbl: txt(ax,(x1+x2)/2,(y1+y2)/2+0.13,lbl,size=6.8,color=DKGREY)
    lnk3(o1,"r",o2,"l","tiene VM"); lnk3(o2,"r",o3,"l","enlaza a")
    lnk3(o1,"bot",o4,"top","usa"); lnk3(o2,"bot",o5,"top","consume")
    lnk3(o3,"bot",o6,"top","notifica")
    save(fig, "luis_4_objetos.png")

def luis_estados():
    fig, ax = plt.subplots(figsize=(12, 10))
    ax.set_xlim(0,12); ax.set_ylim(0,10); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6, 9.72, "Diagrama de Estados – Navegación de Pantallas WPF",
        size=10, bold=True, color=BLUE)
    txt(ax, 6, 9.40, "Luis Fernando Cutiri Vilca", size=8.5, color=LBLUE)
    def state(x,y,w,h,label,fc=LLBLUE):
        r = FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.1",fc=fc,ec=LBLUE,lw=1.3,zorder=2)
        ax.add_patch(r)
        txt(ax,x+w/2,y+h/2,label,size=8.5,bold=True,color=BLUE)
    start = plt.Circle((6,9.1),0.18,fc=BLUE,ec=BLUE,zorder=4); ax.add_patch(start)
    state(4.3,8.1,3.4,0.7,"Login")
    state(4.3,6.8,3.4,0.7,"Dashboard")
    state(0.5,5.3,3.0,0.7,"Módulo Empleados")
    state(4.5,5.3,3.0,0.7,"Módulo Planillas")
    state(8.5,5.3,3.0,0.7,"Módulo Contable")
    state(0.5,3.5,3.0,0.7,"Formulario\nEmpleado")
    state(4.5,3.5,3.0,0.7,"Cálculo\nPlanilla")
    state(8.5,3.5,3.0,0.7,"Registro\nComprobante")
    state(2.5,1.8,3.0,0.7,"Vista Reporte\nPlanilla")
    state(7.5,1.8,3.0,0.7,"Vista Libro\nSUNAT")
    end_o = plt.Circle((6,0.5),0.25,fc="white",ec=BLUE,lw=2,zorder=4); ax.add_patch(end_o)
    end_i = plt.Circle((6,0.5),0.16,fc=BLUE,ec=BLUE,zorder=5); ax.add_patch(end_i)
    def tr(x1,y1,x2,y2,lbl=""):
        arrow(ax,x1,y1,x2,y2,color=DKGREY,lw=1.0)
        if lbl: txt(ax,(x1+x2)/2+0.1,(y1+y2)/2+0.12,lbl,size=6.8,color=DKGREY)
    arrow(ax,6,9.1,6,8.8,color=BLUE,lw=1.2)
    tr(6,8.1,6,7.5,"credenciales OK")
    tr(5.5,6.8,2.0,6.0,"click Empleados"); tr(6.0,6.8,6.0,6.0,"click Planillas"); tr(6.5,6.8,9.5,6.0,"click Contable")
    tr(2.0,5.3,2.0,4.2,"nuevo/editar"); tr(6.0,5.3,6.0,4.2,"calcular"); tr(9.5,5.3,9.5,4.2,"registrar")
    tr(6.0,3.5,4.0,2.5,"generar reporte"); tr(9.5,3.5,8.5,2.5,"generar libro")
    tr(4.0,1.8,5.5,1.1,"logout"); tr(8.5,1.8,6.5,1.1,"logout")
    arrow(ax,6.0,1.8,6.0,0.75,color=DKGREY,lw=1.0)
    save(fig, "luis_5_estados.png")


# ═══════════════════════════════════════════════════════════════
#  DIAGRAMAS – EDISON DAVID SUPO CRUZ (Arquitecto y Admin BD)
# ═══════════════════════════════════════════════════════════════

def edison_casos_uso():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0,12); ax.set_ylim(0,8); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6, 7.72, "Diagrama de Casos de Uso – Arquitecto y Admin. de Base de Datos",
        size=10, bold=True, color=BLUE)
    txt(ax, 6, 7.40, "Edison David Supo Cruz", size=8.5, color=LBLUE)
    sb = FancyBboxPatch((1.8,0.4),8.4,6.7,boxstyle="square,pad=0.05",
        fc="#F5F8FF",ec=LBLUE,lw=1.8,zorder=1)
    ax.add_patch(sb)
    txt(ax,6,7.06,"Sistema ERP – Base de Datos PostgreSQL",size=8,color=LBLUE,bold=True)
    actor(ax, 0.8, 5.5, "Arq.\nBase Datos")
    actor(ax, 0.8, 2.5, "DBA\nOperacional")
    actor(ax, 11.2,4.0, "PostgreSQL\nServidor")
    ucs = [
        (5.5,6.4,"Diseñar esquema\nnormalizado 3NF",0.8,5.5),
        (5.5,5.3,"Crear stored\nprocedures",0.8,5.5),
        (5.5,4.2,"Definir índices\ny constraints",0.8,5.5),
        (5.5,3.1,"Gestionar backups\ny restauraciones",0.8,2.5),
        (5.5,2.0,"Monitorear rendimiento\nde consultas",0.8,2.5),
        (8.8,5.0,"Ejecutar migraciones\nEF Core",11.2,4.0),
        (8.8,3.2,"Optimizar planes\nde ejecución",11.2,4.0),
    ]
    for cx,cy,label,ax_x,ax_y in ucs:
        ellipse_uc(ax,cx,cy,rx=1.35,ry=0.42,label=label,lsize=6.8)
        dx = cx-1.35 if ax_x < cx else cx+1.35
        line(ax,ax_x,ax_y+0.05,dx,cy,color=DKGREY,lw=1.0)
    save(fig, "edison_1_casos_uso.png")

def edison_clases():
    fig, ax = plt.subplots(figsize=(15, 10))
    ax.set_xlim(0,15); ax.set_ylim(0,10); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 7.5, 9.72, "Diagrama de Clases – Esquema de Base de Datos (3NF)",
        size=10, bold=True, color=BLUE)
    txt(ax, 7.5, 9.40, "Edison David Supo Cruz", size=8.5, color=LBLUE)
    clases = [
        (0.2,9.0,3.4,"Empleado",
         ["PK id_empleado: INT","nombre: VARCHAR(100)","cargo: VARCHAR(80)",
          "FK id_tipo_descuento: INT","fecha_ingreso: DATE","activo: BOOLEAN"],
         ["+ getDescuento()","+ getPlanillas()"]),
        (4.2,9.0,3.4,"Planilla",
         ["PK id_planilla: INT","FK id_empleado: INT","periodo: VARCHAR(10)",
          "total_bruto: DECIMAL","total_neto: DECIMAL"],
         ["+ getDetalle()","+ calcular()"]),
        (8.2,9.0,3.3,"DetallePlanilla",
         ["PK id_detalle: INT","FK id_planilla: INT",
          "afp: DECIMAL","onp: DECIMAL","cts: DECIMAL","gratificacion: DECIMAL"],
         ["+ recalcular()"]),
        (11.7,9.0,3.0,"TipoDescuento",
         ["PK id_tipo: INT","nombre: VARCHAR(20)","porcentaje: DECIMAL"],
         ["+ getPorcentaje()"]),
        (0.2,4.5,3.4,"Comprobante",
         ["PK id_comprobante: INT","FK id_tipo_comp: INT",
          "serie: VARCHAR","ruc: VARCHAR(11)","monto: DECIMAL","igv: DECIMAL"],
         ["+ validarRUC()","+ calcularIGV()"]),
        (4.2,4.5,3.4,"LibroContable",
         ["PK id_libro: INT","FK id_tipo_libro: INT",
          "periodo: VARCHAR","fecha_cierre: DATE","estado: VARCHAR"],
         ["+ generar()","+ validarSUNAT()"]),
        (8.2,4.5,3.3,"Usuario",
         ["PK id_usuario: INT","username: VARCHAR","password_hash: VARCHAR",
          "FK id_rol: INT","ultimo_acceso: TIMESTAMP"],
         ["+ verificarPass()","+ getPermisos()"]),
        (11.7,4.5,3.0,"Rol",
         ["PK id_rol: INT","nombre: VARCHAR","descripcion: VARCHAR"],
         ["+ getPermisos()"]),
    ]
    for x,yt,w,name,attrs,methods in clases:
        class_box(ax,x,yt,w,name,attrs,methods,hdr_fc=LGREEN,hdr_color=GREEN)
    y1=9.0-1.3
    line(ax,3.6,y1,4.2,y1,color=GREEN,lw=1.2); arrow(ax,3.59,y1,4.2,y1,color=GREEN)
    txt(ax,3.9,y1+0.14,"1..N",size=6.5,color=GREEN)
    line(ax,7.6,y1,8.2,y1,color=GREEN,lw=1.2); arrow(ax,7.59,y1,8.2,y1,color=GREEN)
    txt(ax,7.9,y1+0.14,"1..N",size=6.5,color=GREEN)
    line(ax,11.2,y1-0.5,11.7,y1-0.5,color=GREEN,lw=0.9,ls="--")
    txt(ax,7.5,0.3,"FK = Clave Foránea  |  Normalización 3NF aplicada",size=7.5,color=GREEN)
    save(fig, "edison_2_clases.png")

def edison_secuencia():
    fig, ax = plt.subplots(figsize=(13, 9))
    ax.set_xlim(0,13); ax.set_ylim(0,9); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6.5, 8.75, "Diagrama de Secuencia – Migración y Stored Procedure BD",
        size=10, bold=True, color=BLUE)
    txt(ax, 6.5, 8.42, "Edison David Supo Cruz", size=8.5, color=LBLUE)
    parts = [
        (1.2,"DBA /\nArquitecto",LGREEN),(3.5,"EF Core\nMigrations",LGREEN),
        (6.0,"PostgreSQL\nServidor",LGREEN),(8.5,"sp_calcular\n_planilla",LGREEN),
        (11.0,"Tabla\nResultados",LGREEN),
    ]
    seq_setup(ax, parts, top_y=8.1, bot_y=0.4)
    msgs = [
        (1.2,3.5,7.4,"1. dotnet ef migrations add Init","sync"),
        (3.5,6.0,6.8,"2. CREATE TABLE EMPLEADO ...","sync"),
        (6.0,3.5,6.2,"   [Migration OK]","return"),
        (3.5,6.0,5.6,"3. CREATE TABLE PLANILLA + FK","sync"),
        (6.0,3.5,5.0,"   [Migration OK]","return"),
        (1.2,6.0,4.4,"4. CREATE PROCEDURE sp_calcular_planilla","sync"),
        (6.0,8.5,3.8,"5. BEGIN TRANSACTION","sync"),
        (8.5,6.0,3.2,"6. SELECT empleados activos","sync"),
        (6.0,8.5,2.6,"   [rows empleados]","return"),
        (8.5,11.0,2.0,"7. INSERT INTO detalle_planilla","sync"),
        (11.0,8.5,1.4,"   [commit OK]","return"),
    ]
    for fx,tx,my,label,mtype in msgs:
        seq_msg(ax,fx,tx,my,label,mtype)
    save(fig, "edison_3_secuencia.png")

def edison_objetos():
    fig, ax = plt.subplots(figsize=(13, 8))
    ax.set_xlim(0,13); ax.set_ylim(0,8); ax.axis("off")
    fig.patch.set_facecolor("white")
    txt(ax, 6.5, 7.72, "Diagrama de Objetos – Instancias de Tablas en BD",
        size=10, bold=True, color=BLUE)
    txt(ax, 6.5, 7.40, "Edison David Supo Cruz", size=8.5, color=LBLUE)
    o1 = obj_box(ax,0.2,7.1,3.3,"emp:001","EMPLEADO",
        ['id_empleado=1','nombre="María López"','cargo="Contadora"',
         'id_tipo_descuento=1','activo=True'],
        hdr_fc=LGREEN,hdr_color=GREEN)
    o2 = obj_box(ax,4.3,7.1,3.3,"plan:001","PLANILLA",
        ['id_planilla=1','id_empleado=1','periodo="2026-05"',
         'total_bruto=2800','total_neto=2436'],
        hdr_fc=LGREEN,hdr_color=GREEN)
    o3 = obj_box(ax,8.4,7.1,3.3,"det:001","DETALLE_PLANILLA",
        ['id_detalle=1','id_planilla=1',
         'afp=280.00','cts=56.00','gratificacion=28.00'],
        hdr_fc=LGREEN,hdr_color=GREEN)
    o4 = obj_box(ax,0.2,3.8,3.3,"td:01","TIPO_DESCUENTO",
        ['id_tipo=1','nombre="AFP"','porcentaje=0.10'],
        hdr_fc=LGREEN,hdr_color=GREEN)
    o5 = obj_box(ax,4.3,3.8,3.3,"comp:001","COMPROBANTE",
        ['id=1','ruc="20123456789"','monto=1180','igv=180'],
        hdr_fc=LGREEN,hdr_color=GREEN)
    o6 = obj_box(ax,8.4,3.8,3.3,"libro:001","LIBRO_CONTABLE",
        ['id=1','tipo="Ventas"','periodo="2026-05"','estado="Validado"'],
        hdr_fc=LGREEN,hdr_color=GREEN)
    def lnk4(o1, s1, o2, s2, lbl=""):
        pts ={"top":(o1[0],o1[1]),"bot":(o1[2],o1[3]),"l":(o1[4],o1[5]),"r":(o1[6],o1[7])}
        pts2={"top":(o2[0],o2[1]),"bot":(o2[2],o2[3]),"l":(o2[4],o2[5]),"r":(o2[6],o2[7])}
        x1,y1=pts[s1]; x2,y2=pts2[s2]
        line(ax,x1,y1,x2,y2,color=GREEN,lw=1.1)
        if lbl: txt(ax,(x1+x2)/2,(y1+y2)/2+0.13,lbl,size=6.8,color=GREEN)
    lnk4(o1,"r",o2,"l","FK 1→N")
    lnk4(o2,"r",o3,"l","FK 1→N")
    lnk4(o4,"r",o1,"bot","FK")
    lnk4(o5,"r",o6,"l","pertenece")
    save(fig, "edison_4_objetos.png")

def edison_normalizacion():
    """Diagrama de normalización 1NF → 2NF → 3NF"""
    fig, axes = plt.subplots(1, 3, figsize=(18, 10))
    fig.patch.set_facecolor("white")
    fig.suptitle("Proceso de Normalización de BD – Edison David Supo Cruz\n"
                 "1FN → 2FN → 3FN",
                 fontsize=11, fontweight="bold", color=BLUE, y=0.98)

    # ── Panel 1: Sin normalizar / 1NF ───────────────────────
    ax1 = axes[0]
    ax1.set_xlim(0,10); ax1.set_ylim(0,14); ax1.axis("off")
    ax1.set_title("1ª Forma Normal (1FN)\nAtributos atómicos, sin grupos repetidos",
                  color=BLUE, fontsize=9, fontweight="bold", pad=8)
    # Tabla sin normalizar
    rect(ax1,0.3,13.0,9.4,0.6,fc="#FFD7D7",ec="#CC0000",lw=1.5)
    txt(ax1,5.0,13.3,"SIN NORMALIZAR – Tabla plana",size=8.5,bold=True,color="#CC0000")
    sin_cols = ["id","nombre","cargo","sal_base","tipo_desc","periodo",
                "bruto","neto","afp","onp","cts","grat","comprobante","igv"]
    for i,c in enumerate(sin_cols):
        fy = 13.0 - (i+1)*0.52
        rect(ax1,0.3,fy,9.4,0.52,fc="#FFE8E8" if i%2==0 else WHITE,ec="#AA0000",lw=0.7)
        txt(ax1,0.6,fy+0.26,c,size=7.5,ha="left",color="#880000")
    arrow(ax1,5,5.5,5,4.8,color=BLUE,lw=2.0,style="-|>")
    rect(ax1,0.3,4.2,9.4,0.58,fc=LLBLUE,ec=BLUE,lw=1.5)
    txt(ax1,5.0,4.51,"1FN – Tabla EMPLEADO_PLANILLA",size=8.5,bold=True,color=BLUE)
    fnf_cols = [("PK","id_emp_plan:INT"),("","id_empleado:INT"),("","nombre:VARCHAR"),
                ("","cargo:VARCHAR"),("","sal_base:DECIMAL"),("","tipo_desc:VARCHAR"),
                ("","periodo:VARCHAR"),("","total_bruto:DECIMAL"),("","total_neto:DECIMAL"),
                ("","afp:DECIMAL"),("","onp:DECIMAL"),("","cts:DECIMAL")]
    for i,(pk,c) in enumerate(fnf_cols):
        fy = 4.2 - (i+1)*0.34
        rect(ax1,0.3,fy,9.4,0.34,fc=LLBLUE if i%2==0 else WHITE,ec=BLUE,lw=0.7)
        col_txt = f"◆ {c}" if pk else f"   {c}"
        txt(ax1,0.5,fy+0.17,col_txt,size=7,ha="left",color=BLUE if pk else BLACK)
    txt(ax1,5.0,0.12,"✓ Sin grupos repetidos, atributos atómicos",size=7.5,color=GREEN,ha="center")

    # ── Panel 2: 2NF ────────────────────────────────────────
    ax2 = axes[1]
    ax2.set_xlim(0,10); ax2.set_ylim(0,14); ax2.axis("off")
    ax2.set_title("2ª Forma Normal (2FN)\nSin dependencias parciales",
                  color=BLUE, fontsize=9, fontweight="bold", pad=8)
    def mini_table(ax, x, y, w, title, rows, fc=LLBLUE, ec=LBLUE, tc=BLUE):
        rect(ax,x,y,w,0.45,fc=ec,ec=ec,lw=1.3)
        txt(ax,x+w/2,y+0.225,title,size=7.5,bold=True,color=WHITE)
        for i,r in enumerate(rows):
            fy = y-(i+1)*0.3
            rect(ax,x,fy,w,0.3,fc=fc if i%2==0 else WHITE,ec=ec,lw=0.6)
            txt(ax,x+0.1,fy+0.15,r,size=6.8,ha="left",color=tc)
        return y - len(rows)*0.3
    b1 = mini_table(ax2,0.3,13.5,9.4,"EMPLEADO",
        ["◆ id_empleado:INT","nombre:VARCHAR(100)","cargo:VARCHAR(80)",
         "salario_base:DECIMAL(10,2)","FK id_tipo_descuento:INT","fecha_ingreso:DATE","activo:BOOLEAN"])
    arrow(ax2,5,b1-0.1,5,b1-0.7,color=BLUE,lw=1.5)
    b2 = mini_table(ax2,0.3,b1-0.9,9.4,"PLANILLA",
        ["◆ id_planilla:INT","FK id_empleado:INT","periodo:VARCHAR(10)",
         "total_bruto:DECIMAL","total_descuentos:DECIMAL","total_neto:DECIMAL"])
    arrow(ax2,5,b2-0.1,5,b2-0.7,color=BLUE,lw=1.5)
    b3 = mini_table(ax2,0.3,b2-0.9,9.4,"DETALLE_PLANILLA",
        ["◆ id_detalle:INT","FK id_planilla:INT",
         "afp:DECIMAL","onp:DECIMAL","cts:DECIMAL","gratificacion:DECIMAL"])
    txt(ax2,5.0,0.22,"✓ Cada atributo depende de toda la clave primaria",size=7.5,color=GREEN,ha="center")

    # ── Panel 3: 3NF ────────────────────────────────────────
    ax3 = axes[2]
    ax3.set_xlim(0,10); ax3.set_ylim(0,14); ax3.axis("off")
    ax3.set_title("3ª Forma Normal (3FN)\nSin dependencias transitivas",
                  color=BLUE, fontsize=9, fontweight="bold", pad=8)
    c1 = mini_table(ax3,0.3,13.5,4.2,"EMPLEADO (3FN)",
        ["◆ id_empleado:INT","nombre:VARCHAR","cargo:VARCHAR",
         "FK id_tipo_desc:INT","fecha_ingreso:DATE"],
        fc="#E8F5E9",ec=GREEN,tc="#1E7A45")
    c2 = mini_table(ax3,5.2,13.5,4.5,"TIPO_DESCUENTO",
        ["◆ id_tipo:INT","nombre:VARCHAR(20)","porcentaje:DECIMAL(5,4)"],
        fc="#E8F5E9",ec=GREEN,tc="#1E7A45")
    line(ax3,4.5,13.05,5.2,13.05,color=GREEN,lw=1.2)
    txt(ax3,4.85,13.2,"FK",size=7,color=GREEN)
    c3 = mini_table(ax3,0.3,c1-0.6,4.2,"PLANILLA (3FN)",
        ["◆ id_planilla:INT","FK id_empleado:INT","periodo:VARCHAR","total_bruto:DECIMAL","total_neto:DECIMAL"],
        fc="#E8F5E9",ec=GREEN,tc="#1E7A45")
    c4 = mini_table(ax3,5.2,c1-0.6,4.5,"DETALLE_PLANILLA",
        ["◆ id_detalle:INT","FK id_planilla:INT","afp:DECIMAL","onp:DECIMAL","cts:DECIMAL","gratificacion:DECIMAL"],
        fc="#E8F5E9",ec=GREEN,tc="#1E7A45")
    line(ax3,4.5,c1-0.8,5.2,c1-0.8,color=GREEN,lw=1.2)
    c5 = mini_table(ax3,0.3,c3-0.6,4.2,"COMPROBANTE",
        ["◆ id_comp:INT","FK id_tipo:INT","ruc:VARCHAR(11)","monto:DECIMAL","igv:DECIMAL"],
        fc="#E8F5E9",ec=GREEN,tc="#1E7A45")
    c6 = mini_table(ax3,5.2,c3-0.6,4.5,"LIBRO_CONTABLE",
        ["◆ id_libro:INT","tipo:VARCHAR","periodo:VARCHAR","estado:VARCHAR"],
        fc="#E8F5E9",ec=GREEN,tc="#1E7A45")
    txt(ax3,5.0,0.22,"✓ Sin dependencias transitivas – Esquema final BCNF",size=7.5,color=GREEN,ha="center")

    plt.tight_layout(rect=[0,0.02,1,0.96])
    save(fig, "edison_5_normalizacion.png")


# ═══════════════════════════════════════════════════════════════
#  MAIN
# ═══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("=== Generando 25 diagramas UML ===")
    print("\n[Diagramas generales del sistema]")
    diag_casos_uso(); diag_clases(); diag_secuencia(); diag_er(); diag_objetos()

    print("\n[Alvis – Sprint / Analista de Requisitos]")
    alvis_casos_uso(); alvis_clases(); alvis_secuencia(); alvis_objetos(); alvis_actividad()

    print("\n[Elias – Backend]")
    elias_casos_uso(); elias_clases(); elias_secuencia(); elias_objetos(); elias_componentes()

    print("\n[Luis – Frontend]")
    luis_casos_uso(); luis_clases(); luis_secuencia(); luis_objetos(); luis_estados()

    print("\n[Edison – Arquitecto y Admin BD]")
    edison_casos_uso(); edison_clases(); edison_secuencia(); edison_objetos()
    edison_normalizacion()

    print(f"\n[OK] 25 diagramas guardados en: {OUT}")
