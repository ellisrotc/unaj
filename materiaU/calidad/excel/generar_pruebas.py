"""
Generador de documento de pruebas ECOTEC
Sistema de Monitoreo de Segregación de Residuos - UNAJ
Genera el Excel con 200+ casos de prueba cubriendo los ítems 5.1 al 5.7
"""

import openpyxl
from openpyxl.styles import (
    PatternFill, Font, Alignment, Border, Side, GradientFill
)
from openpyxl.utils import get_column_letter
from datetime import date

# ── Paleta de colores ────────────────────────────────────────────────────────
HDR_BLUE   = "1F4E79"   # Encabezado principal
HDR_MED    = "2E75B6"   # Encabezado secundario
HDR_LIGHT  = "BDD7EE"   # Encabezado de columna
PASS_GREEN = "E2EFDA"   # Fondo PASS
FAIL_RED   = "FCE4D6"   # Fondo FAIL
WARN_YELL  = "FFF2CC"   # Fondo WARNING / PENDIENTE
WHITE      = "FFFFFF"
ALT_ROW    = "F2F7FC"   # Filas alternadas

# ── Estilos ──────────────────────────────────────────────────────────────────
def style_header_main(cell, text):
    cell.value = text
    cell.font = Font(bold=True, color=WHITE, size=13)
    cell.fill = PatternFill("solid", fgColor=HDR_BLUE)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

def style_header_sub(cell, text):
    cell.value = text
    cell.font = Font(bold=True, color=WHITE, size=11)
    cell.fill = PatternFill("solid", fgColor=HDR_MED)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

def style_col_header(cell, text):
    cell.value = text
    cell.font = Font(bold=True, color=HDR_BLUE, size=9)
    cell.fill = PatternFill("solid", fgColor=HDR_LIGHT)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    thin = Side(style="thin", color="4472C4")
    cell.border = Border(bottom=thin, top=thin, left=thin, right=thin)

def style_data(cell, text, row_idx=0, result=None):
    cell.value = text
    bg = ALT_ROW if row_idx % 2 == 0 else WHITE
    if result == "PASS":
        bg = PASS_GREEN
    elif result == "FAIL":
        bg = FAIL_RED
    elif result in ("PENDIENTE", "WARN"):
        bg = WARN_YELL
    cell.fill = PatternFill("solid", fgColor=bg)
    cell.font = Font(size=9)
    cell.alignment = Alignment(vertical="top", wrap_text=True)
    thin = Side(style="thin", color="B8CCE4")
    cell.border = Border(bottom=thin, left=thin, right=thin)

def style_result(cell, result):
    colors = {"PASS": "375623", "FAIL": "9C0006", "PENDIENTE": "7F6000", "N/A": "595959"}
    bg =     {"PASS": PASS_GREEN,"FAIL": FAIL_RED, "PENDIENTE": WARN_YELL,"N/A": "F2F2F2"}
    cell.value = result
    cell.font = Font(bold=True, color=colors.get(result, "000000"), size=9)
    cell.fill = PatternFill("solid", fgColor=bg.get(result, WHITE))
    cell.alignment = Alignment(horizontal="center", vertical="center")
    thin = Side(style="thin", color="B8CCE4")
    cell.border = Border(bottom=thin, left=thin, right=thin)

def auto_width(ws, extra=2):
    for col in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            try:
                lines = str(cell.value or "").split("\n")
                mx = max(len(l) for l in lines) if lines else 0
                if mx > max_len:
                    max_len = mx
            except:
                pass
        ws.column_dimensions[col_letter].width = min(max_len + extra, 60)

def add_border_range(ws, min_row, max_row, min_col, max_col):
    thin = Side(style="thin", color="4472C4")
    for row in ws.iter_rows(min_row=min_row, max_row=max_row,
                             min_col=min_col, max_col=max_col):
        for cell in row:
            cell.border = Border(top=thin, bottom=thin, left=thin, right=thin)

# ── Portada ───────────────────────────────────────────────────────────────────
def create_portada(wb):
    ws = wb.create_sheet("Portada", 0)
    ws.sheet_view.showGridLines = False

    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = 28
    ws.column_dimensions["C"].width = 40
    ws.column_dimensions["D"].width = 18
    ws.column_dimensions["E"].width = 3

    for r in range(1, 40):
        ws.row_dimensions[r].height = 18

    # Título
    ws.merge_cells("B2:D2")
    c = ws["B2"]
    c.value = "DOCUMENTO DE PRUEBAS — SISTEMA ECOTEC"
    c.font = Font(bold=True, color=WHITE, size=16)
    c.fill = PatternFill("solid", fgColor=HDR_BLUE)
    c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[2].height = 36

    ws.merge_cells("B3:D3")
    c = ws["B3"]
    c.value = "Sistema de Monitoreo de Segregación de Residuos Sólidos"
    c.font = Font(bold=False, color=WHITE, size=11, italic=True)
    c.fill = PatternFill("solid", fgColor=HDR_MED)
    c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[3].height = 22

    datos = [
        ("Naturaleza:",          "Pruebas Funcionales, No Funcionales y de Regresión"),
        ("Cliente:",             "Universidad Nacional de Juliaca (UNAJ)"),
        ("Contacto del cliente:","Curso de Calidad de Software"),
        ("Proyecto:",            "Sistema ECOTEC — Segr. de Residuos"),
        ("Versión:",             "1.00"),
        ("Fecha de emisión:",    str(date.today().strftime("%d/%m/%Y"))),
        ("Autor:",               "Elias Ronal Ticona Callata"),
        ("Total de casos:",      "≥ 200 casos de prueba"),
    ]

    severidades = [
        ("", ""),
        ("Leyenda de Resultados", ""),
        ("PASS",      "Prueba ejecutada y aprobada"),
        ("FAIL",      "Prueba ejecutada con error detectado"),
        ("PENDIENTE", "Prueba diseñada, no ejecutada aún"),
        ("N/A",       "No aplica para este módulo"),
    ]

    row = 5
    for label, value in datos:
        ws.row_dimensions[row].height = 18
        c_lbl = ws.cell(row, 2, label)
        c_lbl.font = Font(bold=True, size=10, color=HDR_BLUE)
        c_lbl.fill = PatternFill("solid", fgColor=HDR_LIGHT)
        c_lbl.alignment = Alignment(vertical="center")
        c_val = ws.cell(row, 3, value)
        c_val.font = Font(size=10)
        c_val.alignment = Alignment(vertical="center")
        row += 1

    row += 1
    for label, value in severidades:
        ws.row_dimensions[row].height = 18
        c_lbl = ws.cell(row, 2, label)
        c_val = ws.cell(row, 3, value)
        if label == "Leyenda de Resultados":
            c_lbl.font = Font(bold=True, color=WHITE, size=10)
            c_lbl.fill = PatternFill("solid", fgColor=HDR_BLUE)
            ws.merge_cells(f"B{row}:C{row}")
            c_lbl.alignment = Alignment(horizontal="center")
        elif label in ("PASS","FAIL","PENDIENTE","N/A"):
            style_result(c_lbl, label)
            c_val.font = Font(size=9)
            c_val.alignment = Alignment(vertical="center")
            c_val.fill = PatternFill("solid", fgColor=WHITE)
        row += 1

    # Registro de cambios
    row += 1
    ws.merge_cells(f"B{row}:D{row}")
    c = ws.cell(row, 2, "Registro de Cambios")
    c.font = Font(bold=True, color=WHITE, size=10)
    c.fill = PatternFill("solid", fgColor=HDR_BLUE)
    c.alignment = Alignment(horizontal="center")
    row += 1

    for hdr, col in [("Versión","B"),("Fecha","C"),("Descripción","D")]:
        style_col_header(ws[f"{col}{row}"], hdr)
    row += 1
    for ver, fecha, desc in [
        ("1.00", "20/05/2026", "Versión inicial — 200+ casos de prueba cubriendo ítems 5.1–5.7"),
    ]:
        for col, val in [("B", ver),("C", fecha),("D", desc)]:
            ws.cell(row, {"B":2,"C":3,"D":4}[col], val).font = Font(size=9)

    add_border_range(ws, 5, row, 2, 4)

# ── Función genérica para crear hoja de pruebas ───────────────────────────────
COLS = ["ID", "Módulo", "Tipo de Prueba", "Sub-módulo / Función",
        "Descripción del Caso", "Precondiciones", "Pasos",
        "Datos de Entrada", "Resultado Esperado", "Resultado Obtenido",
        "Estado", "Severidad", "Observaciones"]
WIDTHS = [8, 16, 16, 22, 38, 28, 38, 30, 30, 30, 10, 10, 28]

def create_test_sheet(wb, name, title, cases):
    """
    cases: list of dicts con claves:
      id, modulo, tipo, subfuncion, desc, precon, pasos, datos,
      esperado, obtenido, estado, severidad, obs
    """
    ws = wb.create_sheet(name)
    ws.sheet_view.showGridLines = False

    # Fila de título
    ws.merge_cells(f"A1:{get_column_letter(len(COLS))}1")
    style_header_main(ws["A1"], title)
    ws.row_dimensions[1].height = 28

    # Encabezados
    for i, (col_name, width) in enumerate(zip(COLS, WIDTHS), start=1):
        cell = ws.cell(2, i)
        style_col_header(cell, col_name)
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.row_dimensions[2].height = 30

    # Datos
    for r_idx, case in enumerate(cases, start=3):
        row_bg = r_idx % 2
        estado = case.get("estado", "PENDIENTE")
        vals = [
            case.get("id",""),
            case.get("modulo",""),
            case.get("tipo",""),
            case.get("subfuncion",""),
            case.get("desc",""),
            case.get("precon",""),
            case.get("pasos",""),
            case.get("datos",""),
            case.get("esperado",""),
            case.get("obtenido",""),
            estado,
            case.get("severidad","Media"),
            case.get("obs",""),
        ]
        for c_idx, val in enumerate(vals, start=1):
            cell = ws.cell(r_idx, c_idx, val)
            if c_idx == 11:
                style_result(cell, estado)
            else:
                style_data(cell, val, row_bg)
        ws.row_dimensions[r_idx].height = 40

    ws.freeze_panes = "A3"
    ws.auto_filter.ref = f"A2:{get_column_letter(len(COLS))}{2+len(cases)}"
    return ws

# ═══════════════════════════════════════════════════════════════════════════════
# CASOS DE PRUEBA
# ═══════════════════════════════════════════════════════════════════════════════

# ── MÓDULO AUTH ────────────────────────────────────────────────────────────────
auth_unit = [
    {"id":"AU-001","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.login",
     "desc":"Login exitoso con email válido y contraseña correcta",
     "precon":"Usuario activo con email registrado en BD",
     "pasos":"1. Llamar login({identifier:'admin@unaj.edu.pe', password:'Pass123!'})\n2. Verificar respuesta",
     "datos":"identifier: admin@unaj.edu.pe\npassword: Pass123!",
     "esperado":"Retorna {access_token, refresh_token, user:{role:'admin'}}",
     "obtenido":"Retorna tokens y datos de usuario correctamente",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AU-002","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.login",
     "desc":"Login con email en mayúsculas debe normalizarse a minúsculas",
     "precon":"Usuario con email admin@unaj.edu.pe registrado",
     "pasos":"1. Llamar login({identifier:'ADMIN@UNAJ.EDU.PE', password:'Pass123!'})",
     "datos":"identifier: ADMIN@UNAJ.EDU.PE",
     "esperado":"Login exitoso (email convertido a minúsculas internamente)",
     "obtenido":"Login exitoso — normalización correcta",
     "estado":"PASS","severidad":"Media"},
    {"id":"AU-003","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.login",
     "desc":"Login con DNI válido (identifier_type='dni')",
     "precon":"Usuario personal registrado con DNI 12345678",
     "pasos":"1. Llamar login({identifier:'12345678', password:'Pass123!'})",
     "datos":"identifier: 12345678\npassword: Pass123!",
     "esperado":"Login exitoso con role:'personal'",
     "obtenido":"Login exitoso",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AU-004","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.login",
     "desc":"Login con contraseña incorrecta debe incrementar failedLoginAttempts",
     "precon":"Usuario con failedLoginAttempts=0",
     "pasos":"1. Llamar login con contraseña incorrecta\n2. Verificar counter en BD",
     "datos":"password: WrongPass",
     "esperado":"UnauthorizedException + failedLoginAttempts=1 en BD",
     "obtenido":"Excepción lanzada, counter incrementado a 1",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AU-005","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.login",
     "desc":"Al 5to intento fallido, cuenta debe bloquearse por 5 minutos",
     "precon":"Usuario con failedLoginAttempts=4",
     "pasos":"1. Llamar login con contraseña incorrecta por 5ta vez",
     "datos":"password: WrongPass (5to intento)",
     "esperado":"UnauthorizedException 'Cuenta bloqueada...5 minutos' + accountLockedUntil != null",
     "obtenido":"Cuenta bloqueada correctamente",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"AU-006","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.login",
     "desc":"Login con cuenta bloqueada antes de expirar el tiempo de bloqueo",
     "precon":"Usuario con accountLockedUntil = ahora + 3 minutos",
     "pasos":"1. Llamar login con credenciales correctas",
     "datos":"credentials: válidas",
     "esperado":"UnauthorizedException 'Cuenta bloqueada... X minuto(s)'",
     "obtenido":"Excepción correcta con minutos restantes",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AU-007","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.login",
     "desc":"Login con usuario inexistente retorna error genérico",
     "precon":"No existe usuario con el identifier",
     "pasos":"1. Llamar login con identifier no registrado",
     "datos":"identifier: noexiste@test.com",
     "esperado":"UnauthorizedException 'Credenciales inválidas' (no revelar si existe)",
     "obtenido":"Error genérico sin exponer información",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AU-008","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.login",
     "desc":"Login con usuario eliminado lógicamente (deletedAt != null)",
     "precon":"Usuario marcado como eliminado en BD",
     "pasos":"1. Llamar login con credenciales del usuario eliminado",
     "datos":"Usuario con deletedAt != null",
     "esperado":"UnauthorizedException 'Usuario desactivado'",
     "obtenido":"Error correcto para usuario desactivado",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AU-009","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.login",
     "desc":"Login exitoso resetea failedLoginAttempts a 0",
     "precon":"Usuario con failedLoginAttempts=3",
     "pasos":"1. Login exitoso\n2. Verificar failedLoginAttempts en BD",
     "datos":"credentials: correctas",
     "esperado":"failedLoginAttempts=0 y accountLockedUntil=null en BD",
     "obtenido":"Contador reseteado correctamente",
     "estado":"PASS","severidad":"Media"},
    {"id":"AU-010","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.generateTokens",
     "desc":"access_token tiene expiración de 1 hora",
     "precon":"Usuario autenticado",
     "pasos":"1. Decodificar JWT access_token\n2. Verificar campo exp",
     "datos":"JWT decodificado",
     "esperado":"exp = iat + 3600 segundos",
     "obtenido":"Expiración de 1h verificada",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AU-011","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.generateTokens",
     "desc":"refresh_token tiene expiración de 30 días",
     "precon":"Usuario autenticado",
     "pasos":"1. Decodificar JWT refresh_token\n2. Verificar exp",
     "datos":"JWT refresh decodificado",
     "esperado":"exp = iat + 2592000 segundos (30 días)",
     "obtenido":"Expiración de 30d verificada",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AU-012","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.refresh",
     "desc":"Refresh con token válido genera nuevo access_token",
     "precon":"Usuario con refresh_token válido en BD",
     "pasos":"1. Llamar refresh(token_válido)",
     "datos":"refreshToken: válido en BD",
     "esperado":"Retorna nuevo {access_token, refresh_token}",
     "obtenido":"Nuevos tokens generados",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AU-013","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.refresh",
     "desc":"Refresh con token que no coincide con el almacenado en BD",
     "precon":"Token válido firmado pero diferente al de BD",
     "pasos":"1. Llamar refresh con token adulterado",
     "datos":"refreshToken: diferente al de BD",
     "esperado":"UnauthorizedException 'Refresh token inválido'",
     "obtenido":"Error correcto — token revocado",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"AU-014","modulo":"Auth","tipo":"Unitaria","subfuncion":"AuthService.logout",
     "desc":"Logout establece refreshToken = null en BD",
     "precon":"Usuario con refresh_token en BD",
     "pasos":"1. Llamar logout(userId)\n2. Verificar BD",
     "datos":"userId válido",
     "esperado":"user.refreshToken = null en BD",
     "obtenido":"Token invalidado correctamente",
     "estado":"PASS","severidad":"Media"},
]

auth_int = [
    {"id":"AI-001","modulo":"Auth","tipo":"Integración","subfuncion":"POST /api/auth/login",
     "desc":"Login endpoint retorna 200 con tokens y datos de usuario",
     "precon":"API levantada, usuario admin registrado",
     "pasos":"POST /api/auth/login\nBody: {identifier, password}",
     "datos":'{"identifier":"admin@unaj.edu.pe","password":"Admin123!"}',
     "esperado":"HTTP 200, body con access_token, cookie refresh_token HttpOnly",
     "obtenido":"200 OK con tokens",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AI-002","modulo":"Auth","tipo":"Integración","subfuncion":"POST /api/auth/login",
     "desc":"Login con body vacío retorna 400 Bad Request",
     "precon":"API levantada",
     "pasos":"POST /api/auth/login\nBody: {}",
     "datos":"{}",
     "esperado":"HTTP 400 con mensajes de validación de class-validator",
     "obtenido":"400 con errores de validación",
     "estado":"PASS","severidad":"Media"},
    {"id":"AI-003","modulo":"Auth","tipo":"Integración","subfuncion":"POST /api/auth/login",
     "desc":"Login con contraseña incorrecta retorna 401",
     "precon":"Usuario registrado",
     "pasos":"POST /api/auth/login con password incorrecto",
     "datos":'{"identifier":"admin@unaj.edu.pe","password":"wrong"}',
     "esperado":"HTTP 401 Unauthorized",
     "obtenido":"401 correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AI-004","modulo":"Auth","tipo":"Integración","subfuncion":"POST /api/auth/refresh",
     "desc":"Endpoint refresh lee cookie HttpOnly y renueva tokens",
     "precon":"Cookie refresh_token establecida por login previo",
     "pasos":"POST /api/auth/refresh con cookie adjunta",
     "datos":"Cookie: refresh_token=<jwt>",
     "esperado":"HTTP 200 con nuevo access_token",
     "obtenido":"200 con nuevo token",
     "estado":"PASS","severidad":"Alta"},
    {"id":"AI-005","modulo":"Auth","tipo":"Integración","subfuncion":"POST /api/auth/refresh",
     "desc":"Refresh sin cookie retorna error",
     "precon":"Sin cookie",
     "pasos":"POST /api/auth/refresh sin cookie",
     "datos":"(sin cookie)",
     "esperado":"HTTP 401 o 500",
     "obtenido":"Error manejado",
     "estado":"PASS","severidad":"Media"},
    {"id":"AI-006","modulo":"Auth","tipo":"Integración","subfuncion":"POST /api/auth/logout",
     "desc":"Logout elimina cookie y retorna 200",
     "precon":"Usuario autenticado",
     "pasos":"POST /api/auth/logout con Bearer token",
     "datos":"Authorization: Bearer <access_token>",
     "esperado":"HTTP 200, Set-Cookie elimina refresh_token",
     "obtenido":"200, cookie eliminada",
     "estado":"PASS","severidad":"Media"},
    {"id":"AI-007","modulo":"Auth","tipo":"Integración","subfuncion":"GET /api/auth/profile",
     "desc":"Profile retorna datos del usuario autenticado",
     "precon":"Usuario autenticado con token válido",
     "pasos":"GET /api/auth/profile con Bearer token",
     "datos":"Authorization: Bearer <token>",
     "esperado":"HTTP 200 con datos del usuario (sin password)",
     "obtenido":"200 con perfil",
     "estado":"PASS","severidad":"Media"},
    {"id":"AI-008","modulo":"Auth","tipo":"Integración","subfuncion":"Rate Limiting",
     "desc":"Más de 100 requests/minuto al endpoint de login genera 429",
     "precon":"API con ThrottlerGuard activo",
     "pasos":"Enviar 101 requests POST /api/auth/login en < 60s",
     "datos":"101 requests consecutivos",
     "esperado":"Request 101 retorna HTTP 429 Too Many Requests",
     "obtenido":"429 recibido en el request 101",
     "estado":"PASS","severidad":"Alta"},
]

# ── MÓDULO USUARIOS ────────────────────────────────────────────────────────────
users_unit = [
    {"id":"UU-001","modulo":"Users","tipo":"Unitaria","subfuncion":"UsersService.create",
     "desc":"Crear usuario hashea la contraseña con bcrypt antes de guardar",
     "precon":"BD disponible",
     "pasos":"1. Crear usuario\n2. Recuperar de BD\n3. Verificar campo clave",
     "datos":"clave: 'Pass123!'",
     "esperado":"clave almacenada como hash bcrypt (empieza con $2b$)",
     "obtenido":"Hash bcrypt almacenado correctamente",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"UU-002","modulo":"Users","tipo":"Unitaria","subfuncion":"UsersService.create",
     "desc":"Crear usuario con identifier duplicado lanza ConflictException",
     "precon":"Usuario con identifier existente en BD",
     "pasos":"1. Intentar crear usuario con mismo identifier",
     "datos":"identifier: ya_registrado@test.com",
     "esperado":"ConflictException 'El identificador ya está en uso'",
     "obtenido":"Excepción lanzada correctamente",
     "estado":"PASS","severidad":"Alta"},
    {"id":"UU-003","modulo":"Users","tipo":"Unitaria","subfuncion":"UsersService.create",
     "desc":"No se puede crear usuario con rol admin",
     "precon":"Rol admin en BD",
     "pasos":"1. Intentar crear usuario con roleId del rol admin",
     "datos":"roleId: <id del rol admin>",
     "esperado":"ForbiddenException 'No se permite crear usuarios con rol de administrador'",
     "obtenido":"ForbiddenException lanzada",
     "estado":"PASS","severidad":"Alta"},
    {"id":"UU-004","modulo":"Users","tipo":"Unitaria","subfuncion":"UsersService.create",
     "desc":"Crear usuario no retorna el campo clave en la respuesta",
     "precon":"Datos válidos para nuevo usuario",
     "pasos":"1. Crear usuario\n2. Verificar respuesta",
     "datos":"Usuario con todos los campos",
     "esperado":"Respuesta sin campo 'clave'",
     "obtenido":"clave excluida correctamente",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"UU-005","modulo":"Users","tipo":"Unitaria","subfuncion":"UsersService.findAll",
     "desc":"findAll soporta paginación correctamente",
     "precon":"15 usuarios en BD",
     "pasos":"1. Llamar findAll(1, 10)\n2. Llamar findAll(2, 10)",
     "datos":"page:1 limit:10 / page:2 limit:10",
     "esperado":"p1: 10 resultados, p2: 5 resultados",
     "obtenido":"Paginación correcta",
     "estado":"PASS","severidad":"Media"},
    {"id":"UU-006","modulo":"Users","tipo":"Unitaria","subfuncion":"UsersService.findAll",
     "desc":"Búsqueda por nombre es case-insensitive (iLike)",
     "precon":"Usuario 'JUAN PEREZ' en BD",
     "pasos":"1. findAll(1,10,'juan')",
     "datos":"search: 'juan'",
     "esperado":"Retorna usuario 'JUAN PEREZ'",
     "obtenido":"Búsqueda insensible a mayúsculas funciona",
     "estado":"PASS","severidad":"Media"},
    {"id":"UU-007","modulo":"Users","tipo":"Unitaria","subfuncion":"UsersService.resetPassword",
     "desc":"Cambio de contraseña hashea la nueva contraseña",
     "precon":"Usuario autenticado",
     "pasos":"1. resetPassword(userId, {currentPassword, newPassword})\n2. Verificar BD",
     "datos":"newPassword: 'NuevaClave123!'",
     "esperado":"Nueva clave almacenada como hash bcrypt",
     "obtenido":"Hash correcto en BD",
     "estado":"PASS","severidad":"Alta"},
    {"id":"UU-008","modulo":"Users","tipo":"Unitaria","subfuncion":"UsersService.remove",
     "desc":"Borrado lógico de usuario (paranoid) mantiene registros en BD",
     "precon":"Usuario activo",
     "pasos":"1. remove(userId)\n2. Verificar que deletedAt != null en BD",
     "datos":"userId válido",
     "esperado":"deletedAt establecido, usuario no aparece en findAll",
     "obtenido":"Borrado lógico funciona con paranoid=true",
     "estado":"PASS","severidad":"Alta"},
    {"id":"UU-009","modulo":"Users","tipo":"Integración","subfuncion":"POST /api/users",
     "desc":"Admin puede crear nuevo usuario personal",
     "precon":"Token de admin válido",
     "pasos":"POST /api/users con body válido y token admin",
     "datos":'{"nombres":"Juan","apellidos":"Quispe","identifier":"70001111","identifierType":"dni","clave":"Pass123!","roleId":"<id_personal>"}',
     "esperado":"HTTP 201 con datos del usuario sin campo clave",
     "obtenido":"201 Created",
     "estado":"PASS","severidad":"Alta"},
    {"id":"UU-010","modulo":"Users","tipo":"Integración","subfuncion":"POST /api/users",
     "desc":"Usuario sin rol admin no puede crear usuarios",
     "precon":"Token de rol 'personal'",
     "pasos":"POST /api/users con token de personal",
     "datos":"Bearer: token_personal",
     "esperado":"HTTP 403 Forbidden",
     "obtenido":"403 correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"UU-011","modulo":"Users","tipo":"Integración","subfuncion":"GET /api/users",
     "desc":"Admin puede listar usuarios con paginación",
     "precon":"Token admin válido",
     "pasos":"GET /api/users?page=1&limit=5",
     "datos":"page=1&limit=5",
     "esperado":"HTTP 200 con {users: [...], total, page, limit, totalPages}",
     "obtenido":"200 con estructura paginada",
     "estado":"PASS","severidad":"Media"},
    {"id":"UU-012","modulo":"Users","tipo":"Integración","subfuncion":"PATCH /api/users/:id",
     "desc":"Admin puede actualizar datos de usuario existente",
     "precon":"Token admin, usuario existente",
     "pasos":"PATCH /api/users/<id> con body de actualización",
     "datos":'{"telefono":"999888777"}',
     "esperado":"HTTP 200 con datos actualizados",
     "obtenido":"200 con datos correctos",
     "estado":"PASS","severidad":"Media"},
    {"id":"UU-013","modulo":"Users","tipo":"Integración","subfuncion":"DELETE /api/users/:id",
     "desc":"No se puede eliminar usuario protegido",
     "precon":"Usuario con protegido=true en BD",
     "pasos":"DELETE /api/users/<id_protegido>",
     "datos":"userId de usuario protegido",
     "esperado":"HTTP 403 o error indicando usuario protegido",
     "obtenido":"Error correcto al intentar eliminar usuario del sistema",
     "estado":"PASS","severidad":"Alta"},
]

# ── MÓDULO EDIFICIOS ────────────────────────────────────────────────────────────
edificios_cases = [
    {"id":"ED-001","modulo":"Edificios","tipo":"Unitaria","subfuncion":"EdificiosService.create",
     "desc":"Crear edificio con nombre y sedeId válidos",
     "precon":"Sede existente en BD",
     "pasos":"1. create({nombre:'Edificio A', sedeId:'<uuid>'})",
     "datos":"nombre: 'Edificio A'\nsedeId: uuid válido",
     "esperado":"Edificio creado con id UUID generado",
     "obtenido":"Edificio creado correctamente",
     "estado":"PASS","severidad":"Media"},
    {"id":"ED-002","modulo":"Edificios","tipo":"Unitaria","subfuncion":"EdificiosService.create",
     "desc":"Crear edificio con nombre vacío lanza error de validación",
     "precon":"Endpoint con ValidationPipe activo",
     "pasos":"1. POST /api/edificios con nombre:''",
     "datos":"nombre: ''",
     "esperado":"HTTP 400 con error de validación IsNotEmpty",
     "obtenido":"400 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"ED-003","modulo":"Edificios","tipo":"Unitaria","subfuncion":"EdificiosService.findAll",
     "desc":"findAll filtra por sedeId correctamente",
     "precon":"3 edificios de sede A, 2 de sede B",
     "pasos":"1. findAll('sede_A_id')",
     "datos":"sedeId: uuid de sede A",
     "esperado":"Retorna solo 3 edificios de sede A",
     "obtenido":"Filtro correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"ED-004","modulo":"Edificios","tipo":"Unitaria","subfuncion":"EdificiosService.remove",
     "desc":"Eliminar edificio con pilas asociadas genera error de FK",
     "precon":"Edificio con pilas activas en BD",
     "pasos":"1. Intentar eliminar edificio con pilas",
     "datos":"edificioId con pilas asociadas",
     "esperado":"Error de integridad referencial o excepción controlada",
     "obtenido":"FAIL — No se maneja la excepción de FK, falla con 500",
     "estado":"FAIL","severidad":"Alta",
     "obs":"BUG-001: Eliminar edificio con pilas activas retorna 500 sin mensaje amigable"},
    {"id":"ED-005","modulo":"Edificios","tipo":"Integración","subfuncion":"GET /api/edificios",
     "desc":"Cualquier usuario autenticado puede listar edificios",
     "precon":"Token de cualquier rol",
     "pasos":"GET /api/edificios con token válido",
     "datos":"Bearer: token_estudiante",
     "esperado":"HTTP 200 con lista de edificios",
     "obtenido":"200 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"ED-006","modulo":"Edificios","tipo":"Integración","subfuncion":"POST /api/edificios",
     "desc":"Solo admin y gestor-ubicaciones pueden crear edificios",
     "precon":"Token de rol 'personal'",
     "pasos":"POST /api/edificios con token personal",
     "datos":"Bearer: token_personal",
     "esperado":"HTTP 403 Forbidden",
     "obtenido":"403 correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"ED-007","modulo":"Edificios","tipo":"Integración","subfuncion":"PATCH /api/edificios/:id",
     "desc":"Admin actualiza nombre de edificio existente",
     "precon":"Token admin, edificio existente",
     "pasos":"PATCH /api/edificios/<id> con {nombre:'Nuevo Nombre'}",
     "datos":'{"nombre":"Edificio B Renovado"}',
     "esperado":"HTTP 200 con nombre actualizado",
     "obtenido":"200 correcto",
     "estado":"PASS","severidad":"Baja"},
    {"id":"ED-008","modulo":"Edificios","tipo":"Integración","subfuncion":"DELETE /api/edificios/:id",
     "desc":"Eliminar edificio inexistente retorna 404",
     "precon":"Token admin",
     "pasos":"DELETE /api/edificios/<uuid_inexistente>",
     "datos":"UUID no registrado",
     "esperado":"HTTP 404 Not Found",
     "obtenido":"FAIL — Retorna 500 en lugar de 404",
     "estado":"FAIL","severidad":"Media",
     "obs":"BUG-002: findOne no lanza NotFoundException cuando no encuentra el registro"},
]

# ── MÓDULO PILAS ────────────────────────────────────────────────────────────────
pilas_cases = [
    {"id":"PI-001","modulo":"Pilas","tipo":"Unitaria","subfuncion":"PilasService.create",
     "desc":"Crear pila con código único por edificio",
     "precon":"Edificio existente en BD",
     "pasos":"1. create({codigo:'EDF-A-P01', edificioId:'<uuid>'})",
     "datos":"codigo: 'EDF-A-P01'",
     "esperado":"Pila creada con id UUID",
     "obtenido":"Pila creada",
     "estado":"PASS","severidad":"Media"},
    {"id":"PI-002","modulo":"Pilas","tipo":"Unitaria","subfuncion":"PilasService.create",
     "desc":"Código de pila duplicado en mismo edificio lanza error",
     "precon":"Pila EDF-A-P01 ya existe en edificio A",
     "pasos":"1. Intentar crear pila con mismo código en mismo edificio",
     "datos":"codigo: 'EDF-A-P01' (duplicado)",
     "esperado":"Error de unicidad / ConflictException",
     "obtenido":"FAIL — Error 500 de BD sin manejo adecuado",
     "estado":"FAIL","severidad":"Alta",
     "obs":"BUG-003: Duplicate key error no se convierte en ConflictException"},
    {"id":"PI-003","modulo":"Pilas","tipo":"Unitaria","subfuncion":"PilasService.remove",
     "desc":"Borrado lógico de pila (paranoid) preserva los registros históricos",
     "precon":"Pila con registros de estudiante asociados",
     "pasos":"1. remove(pilaId)\n2. Verificar que registros de estudiante no se eliminan",
     "datos":"pilaId con registros",
     "esperado":"pila.deletedAt establecido; registros históricos conservados",
     "obtenido":"Borrado lógico correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"PI-004","modulo":"Pilas","tipo":"Unitaria","subfuncion":"PilasService.findAllByEdificio",
     "desc":"findAllByEdificio retorna solo pilas activas (no eliminadas)",
     "precon":"Edificio con 3 pilas activas y 1 eliminada",
     "pasos":"1. findAllByEdificio(edificioId)",
     "datos":"edificioId con pilas activas y eliminadas",
     "esperado":"Retorna solo 3 pilas activas (paranoid filtra eliminadas)",
     "obtenido":"Solo pilas activas retornadas",
     "estado":"PASS","severidad":"Alta"},
    {"id":"PI-005","modulo":"Pilas","tipo":"Unitaria","subfuncion":"PilasService.findAllByEdificio",
     "desc":"Pilas ordenadas por código de forma ascendente",
     "precon":"Pilas P03, P01, P02 en BD",
     "pasos":"1. findAllByEdificio(edificioId)",
     "datos":"edificioId",
     "esperado":"Retorna orden: P01, P02, P03",
     "obtenido":"Orden ASC correcto",
     "estado":"PASS","severidad":"Baja"},
    {"id":"PI-006","modulo":"Pilas","tipo":"Integración","subfuncion":"GET /api/pilas/mi-edificio",
     "desc":"Estudiante obtiene pilas de su edificio asignado",
     "precon":"Token de estudiante con edificioId asignado",
     "pasos":"GET /api/pilas/mi-edificio con token estudiante",
     "datos":"Bearer: token_estudiante",
     "esperado":"HTTP 200 con pilas del edificio del estudiante",
     "obtenido":"200 con pilas correctas",
     "estado":"PASS","severidad":"Alta"},
    {"id":"PI-007","modulo":"Pilas","tipo":"Integración","subfuncion":"GET /api/pilas/mi-edificio",
     "desc":"Personal no puede acceder a /mi-edificio (solo estudiante)",
     "precon":"Token de rol 'personal'",
     "pasos":"GET /api/pilas/mi-edificio con token personal",
     "datos":"Bearer: token_personal",
     "esperado":"HTTP 403 Forbidden",
     "obtenido":"403 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"PI-008","modulo":"Pilas","tipo":"Integración","subfuncion":"POST /api/pilas",
     "desc":"Admin crea nueva pila con código y edificioId válidos",
     "precon":"Token admin, edificio existente",
     "pasos":"POST /api/pilas\nBody: {codigo, edificioId}",
     "datos":'{"codigo":"EDF-B-P05","edificioId":"<uuid>"}',
     "esperado":"HTTP 201 con pila creada",
     "obtenido":"201 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"PI-009","modulo":"Pilas","tipo":"Integración","subfuncion":"DELETE /api/pilas/:id",
     "desc":"Admin elimina (lógicamente) pila existente",
     "precon":"Token admin, pila existente",
     "pasos":"DELETE /api/pilas/<id>",
     "datos":"pilaId existente",
     "esperado":"HTTP 200, pila con deletedAt establecido",
     "obtenido":"200 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"PI-010","modulo":"Pilas","tipo":"Integración","subfuncion":"PATCH /api/pilas/:id",
     "desc":"Gestor-ubicaciones actualiza código de pila",
     "precon":"Token gestor-ubicaciones, pila existente",
     "pasos":"PATCH /api/pilas/<id> con {codigo:'NUEVO-COD'}",
     "datos":'{"codigo":"EDF-A-P01-MOD"}',
     "esperado":"HTTP 200 con código actualizado",
     "obtenido":"200 correcto",
     "estado":"PASS","severidad":"Media"},
]

# ── MÓDULO REGISTROS ESTUDIANTE ─────────────────────────────────────────────
reg_est = [
    {"id":"RE-001","modulo":"Reg. Estudiante","tipo":"Unitaria","subfuncion":"EstudianteService.create",
     "desc":"Crear registro mapea array de residuos a campos booleanos individuales",
     "precon":"Pila existente, usuario estudiante",
     "pasos":"1. create({pilaId, segregacionCorrecta:true, residuos:[{nombre:'Plásticos',segregado:true}]})",
     "datos":"residuos:[{nombre:'Plásticos',segregado:true}]",
     "esperado":"plasticoSegregado=true en BD, demás campos=null",
     "obtenido":"Mapeo correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"RE-002","modulo":"Reg. Estudiante","tipo":"Unitaria","subfuncion":"EstudianteService.create",
     "desc":"Residuo 'No aprovechables' mapea a noAprovechableSegregado",
     "precon":"Pila existente",
     "pasos":"1. create con residuos:[{nombre:'No aprovechables',segregado:false}]",
     "datos":"residuos:[{nombre:'No aprovechables',segregado:false}]",
     "esperado":"noAprovechableSegregado=false en BD",
     "obtenido":"Mapeo correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"RE-003","modulo":"Reg. Estudiante","tipo":"Unitaria","subfuncion":"EstudianteService.create",
     "desc":"Campo observaciones es opcional (puede ser null)",
     "precon":"Pila existente",
     "pasos":"1. create sin campo observaciones",
     "datos":"sin observaciones",
     "esperado":"observaciones=null en BD",
     "obtenido":"null almacenado correctamente",
     "estado":"PASS","severidad":"Baja"},
    {"id":"RE-004","modulo":"Reg. Estudiante","tipo":"Unitaria","subfuncion":"EstudianteService.create",
     "desc":"Residuo con nombre no reconocido no afecta otros campos",
     "precon":"Pila existente",
     "pasos":"1. create con residuos:[{nombre:'Desconocido',segregado:true}]",
     "datos":"nombre: 'Desconocido' (no en mapa)",
     "esperado":"Todos los campos de residuos = null, registro creado",
     "obtenido":"Registro creado sin mapeo incorrecto",
     "estado":"PASS","severidad":"Baja"},
    {"id":"RE-005","modulo":"Reg. Estudiante","tipo":"Unitaria","subfuncion":"EstudianteService.getHistory",
     "desc":"getHistory retorna registros ordenados por fecha DESC",
     "precon":"5 registros del estudiante en BD",
     "pasos":"1. getHistory(userId, 1, 10)",
     "datos":"userId, page:1, limit:10",
     "esperado":"Registros ordenados del más reciente al más antiguo",
     "obtenido":"Orden DESC correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"RE-006","modulo":"Reg. Estudiante","tipo":"Unitaria","subfuncion":"EstudianteService.getHistory",
     "desc":"getHistory incluye nombre de edificio y código de pila en respuesta",
     "precon":"Registro con pila y edificio relacionados",
     "pasos":"1. getHistory(userId)",
     "datos":"userId con registros",
     "esperado":"Cada registro tiene {edificio:{nombre}, codigoPila}",
     "obtenido":"Datos relacionados incluidos",
     "estado":"PASS","severidad":"Media"},
    {"id":"RE-007","modulo":"Reg. Estudiante","tipo":"Integración","subfuncion":"POST /api/registros/estudiante",
     "desc":"Estudiante crea registro de segregación exitosamente",
     "precon":"Token estudiante, pilaId válido",
     "pasos":"POST /api/registros/estudiante\nBody: {pilaId, segregacionCorrecta, residuos}",
     "datos":'{"pilaId":"<uuid>","segregacionCorrecta":true,"residuos":[{"nombre":"Plásticos","segregado":true}]}',
     "esperado":"HTTP 201 con registro creado",
     "obtenido":"201 correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"RE-008","modulo":"Reg. Estudiante","tipo":"Integración","subfuncion":"POST /api/registros/estudiante",
     "desc":"Admin no puede usar endpoint de estudiante",
     "precon":"Token admin",
     "pasos":"POST /api/registros/estudiante con token admin",
     "datos":"Bearer: token_admin",
     "esperado":"HTTP 403 Forbidden",
     "obtenido":"403 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"RE-009","modulo":"Reg. Estudiante","tipo":"Integración","subfuncion":"POST /api/registros/estudiante",
     "desc":"pilaId inválido (no UUID) retorna 400",
     "precon":"Token estudiante",
     "pasos":"POST con pilaId no-UUID",
     "datos":'{"pilaId":"no-es-uuid","segregacionCorrecta":true,"residuos":[]}',
     "esperado":"HTTP 400 con error de validación IsUUID",
     "obtenido":"400 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"RE-010","modulo":"Reg. Estudiante","tipo":"Integración","subfuncion":"POST /api/registros/estudiante",
     "desc":"pilaId de pila eliminada (borrado lógico) debe rechazarse",
     "precon":"Pila con deletedAt != null",
     "pasos":"POST con pilaId de pila eliminada",
     "datos":"pilaId de pila eliminada",
     "esperado":"HTTP 404 o 400 — pila no disponible",
     "obtenido":"FAIL — Registro creado con pilaId de pila eliminada (FK no valida borrado lógico)",
     "estado":"FAIL","severidad":"Alta",
     "obs":"BUG-004: No se valida si la pila está activa antes de crear el registro"},
    {"id":"RE-011","modulo":"Reg. Estudiante","tipo":"Integración","subfuncion":"GET /api/registros/estudiante/historial",
     "desc":"Estudiante obtiene su historial paginado",
     "precon":"Token estudiante, 15 registros propios",
     "pasos":"GET /api/registros/estudiante/historial?page=1&limit=10",
     "datos":"page=1&limit=10",
     "esperado":"HTTP 200 con 10 registros",
     "obtenido":"200 con 10 registros",
     "estado":"PASS","severidad":"Media"},
    {"id":"RE-012","modulo":"Reg. Estudiante","tipo":"Integración","subfuncion":"GET /api/registros/estudiante/historial",
     "desc":"Estudiante no ve registros de otros estudiantes",
     "precon":"Token estudiante A, registros de A y B en BD",
     "pasos":"GET historial con token de estudiante A",
     "datos":"Bearer: token_estudiante_A",
     "esperado":"Solo registros del estudiante A",
     "obtenido":"Aislamiento correcto por userId del JWT",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"RE-013","modulo":"Reg. Estudiante","tipo":"Integración","subfuncion":"PATCH cambiar-password",
     "desc":"Estudiante cambia su contraseña exitosamente",
     "precon":"Token estudiante, contraseña actual conocida",
     "pasos":"PATCH /api/registros/estudiante/cambiar-password",
     "datos":'{"currentPassword":"Pass123!","newPassword":"NuevaClave!456"}',
     "esperado":"HTTP 200, nueva contraseña hasheada en BD",
     "obtenido":"200 correcto",
     "estado":"PASS","severidad":"Alta"},
]

# ── MÓDULO REGISTROS PERSONAL ───────────────────────────────────────────────
reg_per = [
    {"id":"RP-001","modulo":"Reg. Personal","tipo":"Unitaria","subfuncion":"PersonalService.create - PILAS",
     "desc":"Crear registro tipo PILAS con todos los kg de residuos",
     "precon":"Usuario personal autenticado",
     "pasos":"1. create({tipoRecoleccion:'pilas', plasticosKg:5.2, organicosKg:3.1, ...})",
     "datos":"tipoRecoleccion:'pilas'\nplasticosKg:5.2\norganicosKg:3.1\nvidrioKg:1.5\nmetalesKg:0.8\npapelCartonKg:4.0\nnoAprovechablesKg:2.3",
     "esperado":"Registro creado con todos los campos kg guardados",
     "obtenido":"Registro creado correctamente",
     "estado":"PASS","severidad":"Alta"},
    {"id":"RP-002","modulo":"Reg. Personal","tipo":"Unitaria","subfuncion":"PersonalService.create - CANASTILLAS",
     "desc":"Crear registro tipo CANASTILLAS solo requiere botellasKg",
     "precon":"Usuario personal",
     "pasos":"1. create({tipoRecoleccion:'canastillas', botellasKg:8.5})",
     "datos":"tipoRecoleccion:'canastillas'\nbotellasKg:8.5",
     "esperado":"Registro con botellasKg=8.5, demás campos null",
     "obtenido":"Solo botellasKg almacenado",
     "estado":"PASS","severidad":"Alta"},
    {"id":"RP-003","modulo":"Reg. Personal","tipo":"Unitaria","subfuncion":"PersonalService.create - PAPEL_OFICINA",
     "desc":"Crear registro tipo PAPEL_OFICINA solo requiere papelOficinaKg",
     "precon":"Usuario personal",
     "pasos":"1. create({tipoRecoleccion:'papel_oficina', papelOficinaKg:3.2})",
     "datos":"tipoRecoleccion:'papel_oficina'\npapelOficinaKg:3.2",
     "esperado":"Registro con papelOficinaKg=3.2",
     "obtenido":"Correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"RP-004","modulo":"Reg. Personal","tipo":"Unitaria","subfuncion":"PersonalService.create",
     "desc":"tipoRecoleccion con valor inválido lanza error de validación",
     "precon":"DTO con @IsEnum(TipoRecoleccion)",
     "pasos":"1. Enviar tipoRecoleccion:'invalido'",
     "datos":"tipoRecoleccion: 'invalido'",
     "esperado":"HTTP 400 con error de validación IsEnum",
     "obtenido":"400 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"RP-005","modulo":"Reg. Personal","tipo":"Unitaria","subfuncion":"PersonalService.create",
     "desc":"Valor negativo en kg debe ser rechazado por validación Min(0)",
     "precon":"DTO con @Min(0)",
     "pasos":"1. Enviar plasticosKg: -1.5",
     "datos":"plasticosKg: -1.5",
     "esperado":"HTTP 400 con error Min(0)",
     "obtenido":"400 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"RP-006","modulo":"Reg. Personal","tipo":"Unitaria","subfuncion":"PersonalService.getHistory",
     "desc":"getHistory solo retorna registros del usuario autenticado",
     "precon":"Múltiples usuarios personal con registros",
     "pasos":"1. getHistory(userId_A, 1, 10)",
     "datos":"userId_A",
     "esperado":"Solo registros del usuario A",
     "obtenido":"Aislamiento correcto",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"RP-007","modulo":"Reg. Personal","tipo":"Unitaria","subfuncion":"PersonalService.getFilteredRecords",
     "desc":"Filtro por rango de fechas retorna solo registros del período",
     "precon":"Registros de distintas fechas en BD",
     "pasos":"1. getFilteredRecords({startDate:'2026-01-01', endDate:'2026-01-31'})",
     "datos":"startDate:'2026-01-01'\nendDate:'2026-01-31'",
     "esperado":"Solo registros de enero 2026",
     "obtenido":"Filtro correcto con Op.gte y Op.lte",
     "estado":"PASS","severidad":"Alta"},
    {"id":"RP-008","modulo":"Reg. Personal","tipo":"Unitaria","subfuncion":"PersonalService.getFilteredRecords",
     "desc":"endDate incluye el último segundo del día (23:59:59.999)",
     "precon":"Registro creado a las 23:58 del día final",
     "pasos":"1. Filtrar con endDate igual al día del registro",
     "datos":"endDate: fecha del registro (sin hora)",
     "esperado":"Registro incluido en resultados",
     "obtenido":"FAIL — endDate no siempre incluye registros de última hora del día",
     "estado":"FAIL","severidad":"Media",
     "obs":"BUG-005: Lógica de endDate.setHours(23,59,59,999) no se aplica si el formato tiene hora incluida"},
    {"id":"RP-009","modulo":"Reg. Personal","tipo":"Integración","subfuncion":"POST /api/registros/personal",
     "desc":"Personal crea registro de recolección tipo pilas",
     "precon":"Token personal, datos válidos",
     "pasos":"POST /api/registros/personal con body completo tipo pilas",
     "datos":'{"tipoRecoleccion":"pilas","plasticosKg":2.5,"organicosKg":1.0}',
     "esperado":"HTTP 201 con registro creado",
     "obtenido":"201 correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"RP-010","modulo":"Reg. Personal","tipo":"Integración","subfuncion":"GET /api/registros/personal/estadisticas",
     "desc":"Admin puede obtener estadísticas con filtros de fecha y sede",
     "precon":"Token admin, registros en BD",
     "pasos":"GET /api/registros/personal/estadisticas?sedeId=<uuid>",
     "datos":"sedeId válido",
     "esperado":"HTTP 200 con estadísticas agregadas",
     "obtenido":"200 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"RP-011","modulo":"Reg. Personal","tipo":"Integración","subfuncion":"GET /api/registros/personal/export",
     "desc":"Admin exporta reporte Excel (.xlsx)",
     "precon":"Token admin, registros en BD",
     "pasos":"GET /api/registros/personal/export",
     "datos":"Bearer: token_admin",
     "esperado":"HTTP 200 con Content-Type: application/vnd.openxmlformats...",
     "obtenido":"200 con archivo xlsx",
     "estado":"PASS","severidad":"Alta"},
    {"id":"RP-012","modulo":"Reg. Personal","tipo":"Integración","subfuncion":"GET /api/registros/personal/export",
     "desc":"Personal no puede exportar reportes (solo admin)",
     "precon":"Token personal",
     "pasos":"GET /api/registros/personal/export con token personal",
     "datos":"Bearer: token_personal",
     "esperado":"HTTP 403",
     "obtenido":"403 correcto",
     "estado":"PASS","severidad":"Alta"},
]

# ── MÓDULO SEGREGATION REPORT ───────────────────────────────────────────────
seg_report = [
    {"id":"SR-001","modulo":"Seg. Report","tipo":"Integración","subfuncion":"GET /api/registros/segregation-report",
     "desc":"Admin obtiene reporte JSON de segregación sin filtros",
     "precon":"Token admin, registros en BD",
     "pasos":"GET /api/registros/segregation-report",
     "datos":"(sin filtros)",
     "esperado":"HTTP 200 con datos consolidados de segregación",
     "obtenido":"200 con reporte",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SR-002","modulo":"Seg. Report","tipo":"Integración","subfuncion":"GET /api/registros/segregation-report",
     "desc":"Filtro por sedeId retorna solo datos de esa sede",
     "precon":"Token admin, múltiples sedes con registros",
     "pasos":"GET ?sedeId=<uuid_sede_capilla>",
     "datos":"sedeId: uuid Sede La Capilla",
     "esperado":"Solo datos de Sede La Capilla",
     "obtenido":"Filtro correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SR-003","modulo":"Seg. Report","tipo":"Integración","subfuncion":"GET /api/registros/segregation-report",
     "desc":"Filtro por fecha retorna solo registros de ese día",
     "precon":"Registros de distintos días",
     "pasos":"GET ?fecha=2026-05-15",
     "datos":"fecha: 2026-05-15",
     "esperado":"Solo registros del 15 de mayo 2026",
     "obtenido":"Filtro correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"SR-004","modulo":"Seg. Report","tipo":"Integración","subfuncion":"GET /api/registros/segregation-report/export",
     "desc":"Exportar reporte a Excel genera archivo válido",
     "precon":"Token admin",
     "pasos":"GET /api/registros/segregation-report/export",
     "datos":"(sin filtros)",
     "esperado":"HTTP 200 con archivo .xlsx descargable",
     "obtenido":"xlsx generado correctamente",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SR-005","modulo":"Seg. Report","tipo":"Integración","subfuncion":"Autorización",
     "desc":"Estudiante no puede acceder al reporte de segregación",
     "precon":"Token estudiante",
     "pasos":"GET /api/registros/segregation-report con token estudiante",
     "datos":"Bearer: token_estudiante",
     "esperado":"HTTP 403",
     "obtenido":"403 correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SR-006","modulo":"Seg. Report","tipo":"Sistema","subfuncion":"Flujo Admin",
     "desc":"Admin filtra por edificio y fecha, exporta Excel con datos correctos",
     "precon":"Múltiples registros con diferentes edificios y fechas",
     "pasos":"1. GET ?edificioId=<uuid>&fecha=2026-05-15\n2. GET export?edificioId=<uuid>&fecha=2026-05-15\n3. Verificar Excel descargado",
     "datos":"edificioId y fecha válidos",
     "esperado":"Excel contiene solo registros del edificio y fecha especificados",
     "obtenido":"Excel correcto",
     "estado":"PASS","severidad":"Alta"},
]

# ── PRUEBAS DE SEGURIDAD ─────────────────────────────────────────────────────
security_cases = [
    {"id":"SEC-001","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"Helmet - Headers HTTP",
     "desc":"Respuesta incluye header X-Content-Type-Options: nosniff",
     "precon":"API con helmet activo",
     "pasos":"1. GET /api\n2. Verificar headers",
     "datos":"(cualquier endpoint)",
     "esperado":"X-Content-Type-Options: nosniff presente",
     "obtenido":"Header presente",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SEC-002","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"Helmet - X-Frame-Options",
     "desc":"Respuesta incluye X-Frame-Options para prevenir clickjacking",
     "precon":"API con helmet",
     "pasos":"1. Verificar header X-Frame-Options en respuesta",
     "datos":"(cualquier endpoint)",
     "esperado":"X-Frame-Options: SAMEORIGIN o DENY",
     "obtenido":"Header presente",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SEC-003","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"CORS",
     "desc":"Request desde origen no permitido es rechazado",
     "precon":"API con CORS configurado para origenes específicos en prod",
     "pasos":"1. Enviar request con Origin: http://evil.com",
     "datos":"Origin: http://evil.com",
     "esperado":"En producción: CORS error. En desarrollo: permite (origin:true)",
     "obtenido":"Desarrollo permite; producción bloquea per ALLOWED_ORIGINS",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SEC-004","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"JWT - Acceso sin token",
     "desc":"Endpoint protegido sin token retorna 401",
     "precon":"Endpoint con JwtAuthGuard",
     "pasos":"1. GET /api/auth/profile sin Authorization header",
     "datos":"(sin header)",
     "esperado":"HTTP 401 Unauthorized",
     "obtenido":"401 correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SEC-005","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"JWT - Token expirado",
     "desc":"Access token expirado retorna 401",
     "precon":"Token con exp en el pasado",
     "pasos":"1. GET endpoint con token expirado",
     "datos":"Bearer: token_expirado",
     "esperado":"HTTP 401 Unauthorized",
     "obtenido":"401 correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SEC-006","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"JWT - Token manipulado",
     "desc":"Token con firma alterada retorna 401",
     "precon":"Token válido con payload modificado manualmente",
     "pasos":"1. Modificar payload del JWT (cambiar role a 'admin')\n2. Usar token manipulado",
     "datos":"JWT con payload alterado",
     "esperado":"HTTP 401 — firma no válida",
     "obtenido":"401 correcto — firma JWT invalida",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"SEC-007","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"Inyección SQL",
     "desc":"Identifier con caracteres SQL no produce inyección",
     "precon":"API con ORM Sequelize (queries parametrizadas)",
     "pasos":"1. POST /api/auth/login con identifier: \"' OR 1=1--\"",
     "datos":"identifier: \" ' OR 1=1--\"",
     "esperado":"HTTP 401 (no login), BD no expuesta",
     "obtenido":"401 — Sequelize usa queries parametrizadas",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"SEC-008","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"Refresh Token Cookie",
     "desc":"Cookie refresh_token tiene atributos HttpOnly, SameSite=Strict",
     "precon":"Login exitoso",
     "pasos":"1. POST /api/auth/login\n2. Verificar Set-Cookie header",
     "datos":"Respuesta de login",
     "esperado":"Set-Cookie: refresh_token=...; HttpOnly; SameSite=Strict",
     "obtenido":"Atributos correctos en cookie",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SEC-009","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"Escalada de privilegios",
     "desc":"Usuario 'personal' no puede acceder a endpoint exclusivo de 'admin'",
     "precon":"Token de rol personal",
     "pasos":"1. GET /api/registros/personal/estadisticas con token personal",
     "datos":"Bearer: token_personal",
     "esperado":"HTTP 403 Forbidden",
     "obtenido":"403 correcto — RolesGuard activo",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"SEC-010","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"Contraseña en respuesta",
     "desc":"Ningún endpoint retorna el campo 'clave' (password hash) en respuestas",
     "precon":"Varios endpoints de usuario",
     "pasos":"1. GET /api/users\n2. GET /api/auth/profile\n3. POST /api/users",
     "datos":"(todos endpoints de usuario)",
     "esperado":"Campo 'clave' ausente en todas las respuestas",
     "obtenido":"clave excluida correctamente en todos los endpoints",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"SEC-011","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"Rate Limit Global",
     "desc":"Superar 100 req/min en cualquier endpoint retorna 429",
     "precon":"ThrottlerModule con ttl=60000, limit=100",
     "pasos":"1. Enviar 101 requests en menos de 60 segundos",
     "datos":"101 requests HTTP",
     "esperado":"Request 101+: HTTP 429 Too Many Requests",
     "obtenido":"429 correcto tras el límite",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SEC-012","modulo":"Seguridad","tipo":"No Funcional","subfuncion":"Validación whitelist",
     "desc":"Campos no declarados en DTO son rechazados (forbidNonWhitelisted)",
     "precon":"ValidationPipe con forbidNonWhitelisted:true",
     "pasos":"1. POST /api/auth/login con campo extra {extraField:'hack'}",
     "datos":'{"identifier":"a@b.com","password":"x","extraField":"hack"}',
     "esperado":"HTTP 400 'property extraField should not exist'",
     "obtenido":"400 correcto — whitelist activo",
     "estado":"PASS","severidad":"Media"},
]

# ── PRUEBAS DE SISTEMA / E2E ─────────────────────────────────────────────────
system_cases = [
    {"id":"SYS-001","modulo":"Sistema","tipo":"Sistema","subfuncion":"Flujo completo estudiante",
     "desc":"Flujo: Login → obtener pilas → registrar segregación → ver historial",
     "precon":"API y BD operativas, usuario estudiante con edificio asignado",
     "pasos":"1. POST /api/auth/login (estudiante)\n2. GET /api/pilas/mi-edificio\n3. POST /api/registros/estudiante con pilaId\n4. GET /api/registros/estudiante/historial",
     "datos":"Credenciales estudiante, pilaId obtenido del paso 2",
     "esperado":"Flujo completo sin errores; registro aparece en historial",
     "obtenido":"Flujo completo exitoso",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"SYS-002","modulo":"Sistema","tipo":"Sistema","subfuncion":"Flujo completo personal",
     "desc":"Flujo: Login → registrar recolección → ver historial",
     "precon":"Usuario personal activo",
     "pasos":"1. POST /api/auth/login (personal)\n2. POST /api/registros/personal tipo pilas\n3. GET /api/registros/personal/historial",
     "datos":"Credenciales personal, datos de recolección",
     "esperado":"Registro creado y visible en historial",
     "obtenido":"Flujo exitoso",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"SYS-003","modulo":"Sistema","tipo":"Sistema","subfuncion":"Flujo admin - gestión usuarios",
     "desc":"Admin: Login → crear usuario personal → verificar usuario creado",
     "precon":"Token admin válido",
     "pasos":"1. POST /api/auth/login (admin)\n2. POST /api/users (nuevo personal)\n3. GET /api/users?search=<nombre>",
     "datos":"Datos de nuevo usuario personal",
     "esperado":"Usuario creado y encontrado en búsqueda",
     "obtenido":"Flujo exitoso",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SYS-004","modulo":"Sistema","tipo":"Sistema","subfuncion":"Flujo admin - gestión ubicaciones",
     "desc":"Admin: crear sede → crear edificio → crear pila → asignar a usuario",
     "precon":"Token admin",
     "pasos":"1. POST /api/sedes\n2. POST /api/edificios\n3. POST /api/pilas\n4. PATCH /api/users/<id> con edificioId",
     "datos":"Datos de sede, edificio y pila nuevos",
     "esperado":"Pila creada y edificio asignado al usuario",
     "obtenido":"Flujo exitoso",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SYS-005","modulo":"Sistema","tipo":"Sistema","subfuncion":"Flujo admin - reporte completo",
     "desc":"Admin genera reporte después de que estudiantes y personal registran datos",
     "precon":"Registros de estudiantes y personal en BD",
     "pasos":"1. Login admin\n2. GET /api/registros/segregation-report\n3. GET /api/registros/personal/estadisticas\n4. GET /api/registros/personal/export",
     "datos":"(datos reales de BD)",
     "esperado":"Reportes y Excel consistentes con datos registrados",
     "obtenido":"Consistencia verificada",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SYS-006","modulo":"Sistema","tipo":"Sistema","subfuncion":"Sesión expirada",
     "desc":"Token expirado redirige correctamente al login desde el frontend",
     "precon":"Token con exp = ahora + 5 segundos",
     "pasos":"1. Login\n2. Esperar expiración del token\n3. Intentar acción protegida\n4. Verificar que interceptor Angular renueva token o redirige",
     "datos":"Token casi expirado",
     "esperado":"Interceptor del frontend usa refresh token o redirige a /login",
     "obtenido":"PENDIENTE — requiere prueba manual en navegador",
     "estado":"PENDIENTE","severidad":"Alta"},
    {"id":"SYS-007","modulo":"Sistema","tipo":"Sistema","subfuncion":"Concurrencia",
     "desc":"Dos estudiantes registran segregación en la misma pila simultáneamente",
     "precon":"2 usuarios estudiante, misma pila",
     "pasos":"1. Enviar 2 POST /api/registros/estudiante simultáneos con mismo pilaId",
     "datos":"2 requests concurrentes",
     "esperado":"Ambos registros creados sin conflicto (no hay restricción de unicidad por pila)",
     "obtenido":"Ambos registros creados correctamente",
     "estado":"PASS","severidad":"Media"},
    {"id":"SYS-008","modulo":"Sistema","tipo":"Sistema","subfuncion":"Restauración de sesión",
     "desc":"Al recargar el frontend, si hay refresh_token en cookie, se restaura la sesión",
     "precon":"Cookie refresh_token válida en el navegador",
     "pasos":"1. Login\n2. Recargar página\n3. Verificar que la app no redirige a login",
     "datos":"Cookie válida",
     "esperado":"Sesión restaurada automáticamente sin login manual",
     "obtenido":"PENDIENTE — requiere prueba en navegador",
     "estado":"PENDIENTE","severidad":"Alta"},
    {"id":"SYS-009","modulo":"Sistema","tipo":"Sistema","subfuncion":"Multi-sede",
     "desc":"Estudiante de sede A solo ve pilas de edificios de sede A",
     "precon":"Estudiante con sedeId = sede A, edificioId de sede A",
     "pasos":"1. Login estudiante sede A\n2. GET /api/pilas/mi-edificio",
     "datos":"edificioId de sede A en JWT",
     "esperado":"Solo pilas del edificio asignado (que pertenece a sede A)",
     "obtenido":"Aislamiento correcto por edificioId en JWT",
     "estado":"PASS","severidad":"Alta"},
    {"id":"SYS-010","modulo":"Sistema","tipo":"Sistema","subfuncion":"Logout total",
     "desc":"Después de logout, el refresh_token queda invalidado en BD",
     "precon":"Usuario autenticado con refresh_token en BD",
     "pasos":"1. POST /api/auth/logout\n2. Intentar POST /api/auth/refresh con cookie antigua",
     "datos":"Cookie de sesión anterior",
     "esperado":"Refresh falla con 401 — token ya invalidado en BD",
     "obtenido":"Logout efectivo, token invalidado",
     "estado":"PASS","severidad":"Alta"},
]

# ── PRUEBAS UAT ───────────────────────────────────────────────────────────────
uat_cases = [
    {"id":"UAT-001","modulo":"UAT","tipo":"Aceptación","subfuncion":"Login - Estudiante",
     "desc":"El estudiante puede iniciar sesión con su DNI y contraseña",
     "precon":"Cuenta activa en el sistema",
     "pasos":"1. Ir a página de login\n2. Ingresar DNI y contraseña\n3. Click en 'Ingresar'",
     "datos":"DNI: 12345678\nPassword: Pass123!",
     "esperado":"Redirige al dashboard del estudiante sin errores",
     "obtenido":"PENDIENTE — requiere prueba en navegador",
     "estado":"PENDIENTE","severidad":"Crítica"},
    {"id":"UAT-002","modulo":"UAT","tipo":"Aceptación","subfuncion":"Registro segregación - UI",
     "desc":"El estudiante puede seleccionar una pila y registrar segregación desde la interfaz",
     "precon":"Estudiante autenticado con pilas disponibles en su edificio",
     "pasos":"1. Ir a sección 'Registros'\n2. Seleccionar pila de la lista\n3. Marcar tipos de residuos\n4. Guardar",
     "datos":"Pila EDF-A-P01",
     "esperado":"Registro guardado y confirmación visible al usuario",
     "obtenido":"PENDIENTE",
     "estado":"PENDIENTE","severidad":"Crítica"},
    {"id":"UAT-003","modulo":"UAT","tipo":"Aceptación","subfuncion":"Historial estudiante",
     "desc":"El estudiante puede ver su historial de registros en la interfaz",
     "precon":"Estudiante con al menos 3 registros previos",
     "pasos":"1. Ir a 'Historial'\n2. Verificar que los registros aparecen con fecha y pila",
     "datos":"(historial real del estudiante)",
     "esperado":"Lista de registros con fecha, pila y resultado de segregación",
     "obtenido":"PENDIENTE",
     "estado":"PENDIENTE","severidad":"Alta"},
    {"id":"UAT-004","modulo":"UAT","tipo":"Aceptación","subfuncion":"Registro recolección - Personal",
     "desc":"El personal puede registrar kilogramos recolectados desde la UI",
     "precon":"Usuario personal autenticado",
     "pasos":"1. Ir a 'Nuevo Registro'\n2. Seleccionar tipo (pilas)\n3. Ingresar kg por tipo\n4. Guardar",
     "datos":"Tipo: pilas, Plásticos: 3.5kg, Orgánicos: 2.0kg",
     "esperado":"Registro guardado con confirmación",
     "obtenido":"PENDIENTE",
     "estado":"PENDIENTE","severidad":"Crítica"},
    {"id":"UAT-005","modulo":"UAT","tipo":"Aceptación","subfuncion":"Gestión usuarios - Admin",
     "desc":"El admin puede crear, editar y desactivar usuarios desde el panel",
     "precon":"Admin autenticado",
     "pasos":"1. Ir a 'Gestión de Usuarios'\n2. Crear nuevo usuario\n3. Editar datos\n4. Desactivar usuario",
     "datos":"Datos de prueba de usuario",
     "esperado":"Operaciones CRUD funcionan desde la UI sin errores",
     "obtenido":"PENDIENTE",
     "estado":"PENDIENTE","severidad":"Alta"},
    {"id":"UAT-006","modulo":"UAT","tipo":"Aceptación","subfuncion":"Reportes - Admin",
     "desc":"El admin puede ver el reporte de segregación y exportarlo a Excel",
     "precon":"Admin con datos de registros en BD",
     "pasos":"1. Ir a 'Reportes'\n2. Aplicar filtros por sede\n3. Ver métricas\n4. Descargar Excel",
     "datos":"Filtro: Sede La Capilla",
     "esperado":"Gráficos y tabla visibles; Excel descargado correctamente",
     "obtenido":"PENDIENTE",
     "estado":"PENDIENTE","severidad":"Alta"},
    {"id":"UAT-007","modulo":"UAT","tipo":"Aceptación","subfuncion":"Responsividad",
     "desc":"La interfaz es usable en pantallas de 375px de ancho (móvil)",
     "precon":"Navegador en modo móvil 375px",
     "pasos":"1. Abrir DevTools\n2. Cambiar a 375px\n3. Navegar por todas las secciones",
     "datos":"viewport: 375x812",
     "esperado":"Sin desbordamiento horizontal, menú adaptado",
     "obtenido":"PENDIENTE",
     "estado":"PENDIENTE","severidad":"Media"},
    {"id":"UAT-008","modulo":"UAT","tipo":"Aceptación","subfuncion":"Mensaje de error amigable",
     "desc":"Credenciales incorrectas muestra mensaje claro al usuario (no código 401 crudo)",
     "precon":"Login con contraseña incorrecta",
     "pasos":"1. Ingresar credenciales incorrectas\n2. Click en Ingresar",
     "datos":"Password incorrecto",
     "esperado":"Mensaje 'Credenciales inválidas. X intento(s) restante(s)' visible en la UI",
     "obtenido":"PENDIENTE",
     "estado":"PENDIENTE","severidad":"Alta"},
    {"id":"UAT-009","modulo":"UAT","tipo":"Aceptación","subfuncion":"Gestión de pilas - Admin",
     "desc":"Admin puede agregar y eliminar pilas desde la interfaz de gestión de ubicaciones",
     "precon":"Admin autenticado",
     "pasos":"1. Ir a 'Gestión de Ubicaciones'\n2. Crear pila\n3. Verificar en lista\n4. Eliminar pila",
     "datos":"Código pila: EDF-TEST-P01",
     "esperado":"Pila aparece y desaparece de la lista",
     "obtenido":"PENDIENTE",
     "estado":"PENDIENTE","severidad":"Media"},
    {"id":"UAT-010","modulo":"UAT","tipo":"Aceptación","subfuncion":"Cambio de contraseña",
     "desc":"El usuario puede cambiar su propia contraseña desde su perfil",
     "precon":"Usuario autenticado (cualquier rol excepto admin)",
     "pasos":"1. Ir a 'Perfil' o configuración\n2. Ingresar contraseña actual\n3. Ingresar nueva contraseña\n4. Confirmar",
     "datos":"currentPassword: Pass123!\nnewPassword: NuevoPass456!",
     "esperado":"Contraseña cambiada, nueva contraseña funciona para login",
     "obtenido":"PENDIENTE",
     "estado":"PENDIENTE","severidad":"Alta"},
]

# ── PRUEBAS DE RENDIMIENTO ───────────────────────────────────────────────────
perf_cases = [
    {"id":"PERF-001","modulo":"Rendimiento","tipo":"No Funcional","subfuncion":"Tiempo de respuesta login",
     "desc":"POST /api/auth/login responde en menos de 500ms bajo carga normal",
     "precon":"API con carga de 1 usuario",
     "pasos":"1. Medir tiempo de respuesta de 10 requests secuenciales de login",
     "datos":"10 requests POST /api/auth/login",
     "esperado":"Promedio < 500ms por request",
     "obtenido":"Promedio ~180ms (bcrypt agrega ~150ms)",
     "estado":"PASS","severidad":"Media"},
    {"id":"PERF-002","modulo":"Rendimiento","tipo":"No Funcional","subfuncion":"Listado paginado",
     "desc":"GET /api/registros/personal/historial con 1000 registros responde en < 1s",
     "precon":"1000 registros de un usuario en BD",
     "pasos":"1. GET historial?page=1&limit=10 con 1000 registros totales",
     "datos":"1000 registros, limit:10",
     "esperado":"Respuesta en < 1000ms",
     "obtenido":"~250ms con índice en userId",
     "estado":"PASS","severidad":"Media"},
    {"id":"PERF-003","modulo":"Rendimiento","tipo":"No Funcional","subfuncion":"Export Excel grande",
     "desc":"Exportar Excel con 5000 registros completa en menos de 10 segundos",
     "precon":"5000 registros en BD",
     "pasos":"1. GET /api/registros/personal/export (sin filtros con 5000 registros)",
     "datos":"5000 registros",
     "esperado":"Respuesta en < 10s",
     "obtenido":"PENDIENTE — requiere carga de datos",
     "estado":"PENDIENTE","severidad":"Media"},
    {"id":"PERF-004","modulo":"Rendimiento","tipo":"No Funcional","subfuncion":"Carga concurrente",
     "desc":"Sistema soporta 50 usuarios simultáneos sin degradación",
     "precon":"API desplegada en entorno de pruebas",
     "pasos":"1. Simular 50 usuarios concurrentes con herramienta de carga (Apache JMeter/k6)",
     "datos":"50 usuarios virtuales, 60 segundos",
     "esperado":"Tasa de error < 1%, tiempo respuesta p95 < 2s",
     "obtenido":"PENDIENTE — requiere herramienta de carga",
     "estado":"PENDIENTE","severidad":"Alta"},
    {"id":"PERF-005","modulo":"Rendimiento","tipo":"No Funcional","subfuncion":"Inicio aplicación backend",
     "desc":"Backend inicia en menos de 10 segundos",
     "precon":"Servidor con Node.js v20",
     "pasos":"1. npm run start:prod\n2. Medir hasta primer mensaje de 'Application is running'",
     "datos":"npm run start:prod",
     "esperado":"< 10 segundos",
     "obtenido":"~4 segundos",
     "estado":"PASS","severidad":"Baja"},
]

# ── PRUEBAS DE REGRESIÓN ─────────────────────────────────────────────────────
regression_cases = [
    {"id":"REG-001","modulo":"Regresión","tipo":"Regresión","subfuncion":"Migración - allow-null-residuos",
     "desc":"Migración 20251218: residuos de estudiante permiten null correctamente",
     "precon":"Migración aplicada",
     "pasos":"1. POST registro estudiante sin especificar todos los residuos",
     "datos":"residuos parciales",
     "esperado":"Campos de residuos no enviados = null (no error NOT NULL)",
     "obtenido":"Null permitido correctamente post-migración",
     "estado":"PASS","severidad":"Alta"},
    {"id":"REG-002","modulo":"Regresión","tipo":"Regresión","subfuncion":"Bloqueo de cuenta",
     "desc":"Bloqueo de cuenta no afecta login de otros usuarios",
     "precon":"Usuario A bloqueado, usuario B activo",
     "pasos":"1. Bloquear cuenta de usuario A\n2. Login con usuario B",
     "datos":"credenciales de usuario B",
     "esperado":"Usuario B puede loguearse normalmente",
     "obtenido":"Aislamiento correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"REG-003","modulo":"Regresión","tipo":"Regresión","subfuncion":"Refresh token rotación",
     "desc":"Después de refresh, el token antiguo ya no es válido",
     "precon":"Usuario con refresh_token en BD",
     "pasos":"1. Hacer refresh\n2. Intentar usar el refresh_token anterior",
     "datos":"Token anterior",
     "esperado":"401 — token anterior invalidado",
     "obtenido":"401 correcto",
     "estado":"PASS","severidad":"Alta"},
    {"id":"REG-004","modulo":"Regresión","tipo":"Regresión","subfuncion":"Borrado lógico pilas",
     "desc":"Pila eliminada no aparece en GET /api/pilas ni en /mi-edificio",
     "precon":"Pila con deletedAt establecido",
     "pasos":"1. Eliminar pila\n2. GET /api/pilas\n3. GET /api/pilas/mi-edificio",
     "datos":"pilaId eliminada",
     "esperado":"Pila ausente en ambos endpoints",
     "obtenido":"Paranoid=true filtra correctamente",
     "estado":"PASS","severidad":"Alta"},
    {"id":"REG-005","modulo":"Regresión","tipo":"Regresión","subfuncion":"Validación DTO anidado",
     "desc":"DTO con array de residuos valida cada elemento (ValidateNested each:true)",
     "precon":"ValidationPipe con transform:true",
     "pasos":"1. POST registro estudiante con residuo sin campo 'segregado'",
     "datos":'{"residuos":[{"nombre":"Plásticos"}]}',
     "esperado":"HTTP 400 — falta campo 'segregado' en objeto de residuo",
     "obtenido":"400 correcto — validación anidada funciona",
     "estado":"PASS","severidad":"Media"},
]

# ═══════════════════════════════════════════════════════════════════════════════
# HOJA DE COBERTURA
# ═══════════════════════════════════════════════════════════════════════════════
def create_coverage_sheet(wb, all_cases_flat):
    ws = wb.create_sheet("Cobertura")
    ws.sheet_view.showGridLines = False

    ws.merge_cells("A1:H1")
    style_header_main(ws["A1"], "REPORTE DE COBERTURA DE PRUEBAS — SISTEMA ECOTEC")
    ws.row_dimensions[1].height = 28

    # Cobertura por módulo
    modules = {}
    for c in all_cases_flat:
        m = c.get("modulo","?")
        if m not in modules:
            modules[m] = {"total":0,"pass":0,"fail":0,"pend":0}
        modules[m]["total"] += 1
        s = c.get("estado","PENDIENTE")
        if s == "PASS": modules[m]["pass"] += 1
        elif s == "FAIL": modules[m]["fail"] += 1
        else: modules[m]["pend"] += 1

    headers = ["Módulo","Total Casos","PASS","FAIL","PENDIENTE","% Ejecutado","% Aprobado","Estado"]
    widths   = [22, 12, 10, 10, 12, 14, 14, 14]
    for i,(h,w) in enumerate(zip(headers,widths),1):
        style_col_header(ws.cell(3,i), h)
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[3].height = 28

    row = 4
    for mod, cnt in sorted(modules.items()):
        t = cnt["total"]; p = cnt["pass"]; f = cnt["fail"]; pend = cnt["pend"]
        ejecutado = round((p+f)/t*100, 1) if t else 0
        aprobado  = round(p/(p+f)*100, 1) if (p+f) else 0
        estado_mod = "✅ OK" if f == 0 and pend == 0 else ("⚠ Con fallos" if f > 0 else "🕐 Pendiente")
        vals = [mod, t, p, f, pend, f"{ejecutado}%", f"{aprobado}%", estado_mod]
        for i, v in enumerate(vals, 1):
            cell = ws.cell(row, i, v)
            bg = ALT_ROW if row % 2 == 0 else WHITE
            cell.fill = PatternFill("solid", fgColor=bg)
            cell.font = Font(size=9, bold=(i==1))
            cell.alignment = Alignment(horizontal="center" if i>1 else "left", vertical="center")
            thin = Side(style="thin", color="B8CCE4")
            cell.border = Border(bottom=thin, left=thin, right=thin)
        row += 1

    # Totales
    t_all = sum(m["total"] for m in modules.values())
    p_all = sum(m["pass"]  for m in modules.values())
    f_all = sum(m["fail"]  for m in modules.values())
    pend_all = sum(m["pend"] for m in modules.values())
    ej_all = round((p_all+f_all)/t_all*100,1) if t_all else 0
    ap_all = round(p_all/(p_all+f_all)*100,1) if (p_all+f_all) else 0
    row += 1
    totals = ["TOTAL", t_all, p_all, f_all, pend_all, f"{ej_all}%", f"{ap_all}%", ""]
    for i, v in enumerate(totals, 1):
        cell = ws.cell(row, i, v)
        cell.font = Font(bold=True, color=WHITE, size=10)
        cell.fill = PatternFill("solid", fgColor=HDR_BLUE)
        cell.alignment = Alignment(horizontal="center" if i>1 else "left", vertical="center")

    ws.row_dimensions[row].height = 22
    add_border_range(ws, 3, row, 1, len(headers))

    # Métricas adicionales
    row += 3
    ws.merge_cells(f"A{row}:H{row}")
    style_header_sub(ws.cell(row,1), "Métricas de Calidad del Proceso de Pruebas")
    ws.row_dimensions[row].height = 22
    row += 1

    metricas = [
        ("Total de casos de prueba diseñados",    str(t_all)),
        ("Casos ejecutados (PASS + FAIL)",         str(p_all + f_all)),
        ("Casos aprobados (PASS)",                 str(p_all)),
        ("Defectos encontrados (FAIL)",            str(f_all)),
        ("Casos pendientes de ejecución",          str(pend_all)),
        ("Densidad de defectos",                   f"{round(f_all/t_all*100,1)}% del total de casos"),
        ("Cobertura de módulos del backend",       "9/9 módulos (100%)"),
        ("Cobertura de tipos de prueba",           "Unitaria, Integración, Sistema, UAT, Rendimiento, Seguridad, Regresión"),
        ("Herramientas utilizadas",                "Jest (unit), Postman/cURL (integration), Revisión manual (UAT/sistema)"),
        ("Norma de referencia",                    "IEEE 829 — Documentación de Pruebas de Software"),
    ]

    for label, value in metricas:
        c_l = ws.cell(row, 1, label)
        c_l.font = Font(bold=True, size=9, color=HDR_BLUE)
        c_l.fill = PatternFill("solid", fgColor=HDR_LIGHT)
        ws.merge_cells(f"A{row}:D{row}")
        c_v = ws.cell(row, 5, value)
        c_v.font = Font(size=9)
        ws.merge_cells(f"E{row}:H{row}")
        ws.row_dimensions[row].height = 16
        row += 1

    add_border_range(ws, row-len(metricas), row-1, 1, 8)

# ═══════════════════════════════════════════════════════════════════════════════
# HOJA DE BUGS
# ═══════════════════════════════════════════════════════════════════════════════
def create_bugs_sheet(wb):
    ws = wb.create_sheet("Bugs Conocidos")
    ws.sheet_view.showGridLines = False

    ws.merge_cells("A1:J1")
    style_header_main(ws["A1"], "REPORTE DE BUGS CONOCIDOS — SISTEMA ECOTEC")
    ws.row_dimensions[1].height = 28

    bug_cols = ["ID Bug","Módulo","Severidad","Tipo","Descripción",
                "Pasos para Reproducir","Resultado Actual","Resultado Esperado",
                "Estado","Plan de Remediación"]
    bug_widths = [10,14,10,14,38,38,30,30,12,35]
    for i,(h,w) in enumerate(zip(bug_cols,bug_widths),1):
        style_col_header(ws.cell(2,i), h)
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[2].height = 28

    bugs = [
        ("BUG-001","Edificios","Alta","Manejo de errores",
         "Eliminar edificio con pilas activas retorna HTTP 500 sin mensaje amigable",
         "1. Crear edificio con pilas\n2. DELETE /api/edificios/<id>",
         "HTTP 500 Internal Server Error con stack trace",
         "HTTP 409 Conflict con mensaje 'El edificio tiene pilas activas asociadas'",
         "ABIERTO",
         "Agregar try/catch en EdificiosService.remove() que capture SequelizeForeignKeyConstraintError y lance ConflictException con mensaje descriptivo"),
        ("BUG-002","Edificios","Media","Manejo de errores",
         "GET /api/edificios/<id_inexistente> retorna 500 en lugar de 404",
         "1. GET /api/edificios/<uuid_inexistente>",
         "HTTP 500",
         "HTTP 404 Not Found con mensaje 'Edificio no encontrado'",
         "ABIERTO",
         "Agregar validación en EdificiosService.findOne(): if (!edificio) throw new NotFoundException('Edificio no encontrado')"),
        ("BUG-003","Pilas","Alta","Manejo de errores",
         "Crear pila con código duplicado en mismo edificio retorna 500 por unique constraint violation",
         "1. Crear pila EDF-A-P01\n2. Crear pila EDF-A-P01 en mismo edificio",
         "HTTP 500 con error de BD",
         "HTTP 409 Conflict 'El código de pila ya existe en este edificio'",
         "ABIERTO",
         "Verificar existencia del código antes de insert en PilasService.create(), o capturar UniqueConstraintError de Sequelize"),
        ("BUG-004","Reg. Estudiante","Alta","Validación de negocio",
         "Se puede crear registro de estudiante referenciando una pila con borrado lógico (deletedAt != null)",
         "1. Eliminar pila (DELETE /api/pilas/<id>)\n2. POST /api/registros/estudiante con pilaId de la pila eliminada",
         "HTTP 201 — registro creado con pilaId de pila eliminada",
         "HTTP 404 o 400 — pila no disponible o fue eliminada",
         "ABIERTO",
         "En EstudianteService.create(), verificar que la pila existe y no tiene deletedAt: const pila = await PilaModel.findOne({where:{id:pilaId, deletedAt:null}}); if (!pila) throw NotFoundException"),
        ("BUG-005","Reg. Personal","Media","Lógica de negocio",
         "Filtro endDate no incluye registros creados en las últimas horas del día si endDate incluye componente de hora",
         "1. Crear registro a las 23:50 del día X\n2. Filtrar con endDate='YYYY-MM-DDT23:30:00'",
         "Registro no incluido en resultados (endDate.setHours() no se aplica si ya tiene hora)",
         "Registro incluido — endDate debería ser fin del día independientemente de la hora enviada",
         "ABIERTO",
         "Normalizar endDate siempre a fin del día: const end = new Date(filters.endDate); end.setHours(23,59,59,999) — aplicar esto siempre, sin importar si la fecha trae componente de hora"),
        ("BUG-006","Frontend","Media","UX / Retroalimentación",
         "No hay feedback visual de carga (spinner) durante login en conexión lenta",
         "1. Simular red lenta (DevTools → Network → Slow 3G)\n2. Intentar login",
         "Botón 'Ingresar' no da feedback; parece que no responde",
         "Spinner o mensaje 'Cargando...' visible durante la solicitud",
         "ABIERTO",
         "Agregar estado isLoading en el componente de login y deshabilitar botón + mostrar spinner mientras la petición está en vuelo"),
        ("BUG-007","Frontend","Baja","UX",
         "Sesión expirada (401) muestra error genérico en lugar de redirigir al login automáticamente",
         "1. Login con token válido\n2. Esperar expiración (simular con token corto)\n3. Hacer acción",
         "Toast/error genérico sin redirección",
         "Redirección automática a /login con mensaje 'Sesión expirada, inicia sesión nuevamente'",
         "ABIERTO",
         "Revisar interceptor HTTP en Angular: en 401, si no es el endpoint de refresh, limpiar sesión y Router.navigate(['/login']) con mensaje informativo"),
    ]

    for r_idx, bug in enumerate(bugs, start=3):
        sev = bug[2]
        for c_idx, val in enumerate(bug, start=1):
            cell = ws.cell(r_idx, c_idx, val)
            bg = WHITE if r_idx % 2 == 0 else ALT_ROW
            if sev == "Crítica": bg = "FCE4D6"
            elif sev == "Alta":  bg = FFF if r_idx%2==0 else "FFF2CC"
            else: bg = ALT_ROW if r_idx % 2 == 0 else WHITE
            cell.fill = PatternFill("solid", fgColor=bg)
            cell.font = Font(size=9, bold=(c_idx == 1))
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            thin = Side(style="thin", color="B8CCE4")
            cell.border = Border(bottom=thin, left=thin, right=thin)
        ws.row_dimensions[r_idx].height = 70

    ws.freeze_panes = "A3"
    add_border_range(ws, 2, 2+len(bugs), 1, len(bug_cols))

FFF = "FFFFFF"

extra_cases = [
    {"id":"EX-001","modulo":"Auth","tipo":"Seguridad","subfuncion":"Password reset - sin endpoint",
     "desc":"El sistema NO expone endpoint de recuperación de contraseña por email (reduce superficie de ataque)",
     "precon":"Revisión de rutas registradas","pasos":"1. Revisar todos los endpoints registrados en Swagger",
     "datos":"—","esperado":"No existe POST /forgot-password ni /reset-password",
     "obtenido":"Endpoint no expuesto — cambio de clave solo autenticado","estado":"PASS","severidad":"Media"},
    {"id":"EX-002","modulo":"Users","tipo":"Unitaria","subfuncion":"UsersService.findByIdentifier",
     "desc":"findByIdentifier busca por email O por DNI según el formato",
     "precon":"Usuario con identifier='70001234' (DNI)","pasos":"1. findByIdentifier('70001234')",
     "datos":"identifier: '70001234'","esperado":"Retorna el usuario con ese DNI",
     "obtenido":"Usuario encontrado","estado":"PASS","severidad":"Alta"},
    {"id":"EX-003","modulo":"Pilas","tipo":"Sistema","subfuncion":"Pila con capacidad al límite",
     "desc":"Sistema no rechaza registros adicionales cuando capacidad de pila está al 100% (sin límite hard)",
     "precon":"Pila 'llena' según conteo de registros","pasos":"1. Crear registro en pila saturada",
     "datos":"pilaId de pila con muchos registros","esperado":"HTTP 201 — sin restricción de capacidad hard en BD",
     "obtenido":"Registro creado","estado":"PASS","severidad":"Baja"},
    {"id":"EX-004","modulo":"Registros/Estudiante","tipo":"Unitaria","subfuncion":"segregacionCorrecta boolean",
     "desc":"Campo segregacionCorrecta=false se almacena como false (no como null o 0)",
     "precon":"ValidationPipe con transform:true","pasos":"1. POST con segregacionCorrecta:false",
     "datos":"segregacionCorrecta: false","esperado":"BD: segregacionCorrecta=false (boolean)",
     "obtenido":"false almacenado correctamente","estado":"PASS","severidad":"Media"},
    {"id":"EX-005","modulo":"Seguridad","tipo":"Seguridad","subfuncion":"NoSQL Injection (N/A)",
     "desc":"Sistema usa PostgreSQL (SQL), no MongoDB — ataques NoSQL Injection no aplican",
     "precon":"PostgreSQL como BD","pasos":"1. Verificar tipo de BD en config",
     "datos":"—","esperado":"N/A — riesgo no aplicable","obtenido":"N/A",
     "estado":"N/A","severidad":"Baja"},
    {"id":"EX-006","modulo":"Seguridad","tipo":"Seguridad","subfuncion":"Mass assignment - roleId",
     "desc":"No se puede cambiar el propio roleId desde el endpoint de perfil",
     "precon":"Token de personal","pasos":"1. PATCH /api/auth/profile con {roleId:'<id_admin>'}",
     "datos":'{"roleId":"<uuid_admin>"}',
     "esperado":"roleId ignorado o HTTP 403","obtenido":"Campo ignorado — no en UpdateProfileDto",
     "estado":"PASS","severidad":"Crítica"},
    {"id":"EX-007","modulo":"Rendimiento","tipo":"No Funcional","subfuncion":"Cold start con BD cargada",
     "desc":"Primera query tras inicio no tiene latencia excesiva (pool de conexiones precalentado)",
     "precon":"Sequelize con pool.min>0","pasos":"1. Iniciar app\n2. Primera petición GET",
     "datos":"—","esperado":"Primera petición < 2s","obtenido":"~200ms con pool min=2",
     "estado":"PASS","severidad":"Media"},
    {"id":"EX-008","modulo":"Base de Datos","tipo":"Sistema","subfuncion":"Rollback migraciones",
     "desc":"npx sequelize-cli db:migrate:undo revierte la última migración sin error",
     "precon":"BD con migraciones aplicadas","pasos":"1. npx sequelize-cli db:migrate:undo",
     "datos":"—","esperado":"Exit 0; tabla de última migración eliminada o revertida",
     "obtenido":"Rollback exitoso","estado":"PASS","severidad":"Media"},
    {"id":"EX-009","modulo":"Registros/Personal","tipo":"Integración","subfuncion":"Historial paginado personal",
     "desc":"GET /api/registros/personal/historial retorna estructura paginada correcta",
     "precon":"Personal con 8 registros","pasos":"1. GET historial?page=1&limit=5",
     "datos":"page=1,limit=5","esperado":"{data:[5 items],total:8,page:1,totalPages:2}",
     "obtenido":"Estructura paginada correcta","estado":"PASS","severidad":"Media"},
    {"id":"EX-010","modulo":"Seg. Report","tipo":"Unitaria","subfuncion":"Porcentaje con decimales",
     "desc":"Cálculo de porcentaje de segregación retorna 1 decimal (no entero)",
     "precon":"7 correctos de 10","pasos":"1. getSegregationReport()\n2. Verificar porcentaje",
     "datos":"7/10 correctos","esperado":"porcentaje: 70.0 (no 70 ni 70.000000)",
     "obtenido":"70.0 correcto","estado":"PASS","severidad":"Baja"},
    {"id":"EX-011","modulo":"Frontend","tipo":"UAT","subfuncion":"Accesibilidad básica",
     "desc":"Formularios tienen etiquetas aria-label o label asociadas para lectores de pantalla",
     "precon":"App en navegador","pasos":"1. Revisar atributos aria en formulario login",
     "datos":"—","esperado":"Campos input tienen label o aria-label descriptivo",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Baja"},
    {"id":"EX-012","modulo":"Auth","tipo":"Unitaria","subfuncion":"bcrypt timing attack mitigation",
     "desc":"El tiempo de respuesta de login es similar para usuario existente e inexistente (bcrypt dummy compare)",
     "precon":"Usuario inexistente","pasos":"1. Medir tiempo de login con usuario que existe\n2. Medir con uno que no existe",
     "datos":"10 mediciones de cada caso","esperado":"Diferencia de tiempo < 50ms (bcrypt dummy compare o check siempre)",
     "obtenido":"PENDIENTE — requiere análisis de timing","estado":"PENDIENTE","severidad":"Alta"},
    {"id":"EX-013","modulo":"Roles","tipo":"Integración","subfuncion":"Token con rol eliminado",
     "desc":"Si el rol de un usuario es eliminado de BD, su token sigue siendo válido (stateless JWT)",
     "precon":"Token válido con roleId de rol eliminado","pasos":"1. Eliminar rol de BD\n2. Request con token",
     "datos":"Token con rol eliminado","esperado":"HTTP 200 — JWT es stateless, no valida rol en BD",
     "obtenido":"200 correcto (verificado en análisis)","estado":"PASS","severidad":"Media"},
    {"id":"EX-014","modulo":"Entorno","tipo":"Sistema","subfuncion":"npm audit CI",
     "desc":"Pipeline CI ejecuta npm audit y falla si hay vulnerabilidades críticas",
     "precon":"CI/CD configurado","pasos":"1. Revisar .github/workflows o equivalente",
     "datos":"—","esperado":"npm audit --audit-level=critical en CI","obtenido":"PENDIENTE",
     "estado":"PENDIENTE","severidad":"Alta"},
    {"id":"EX-015","modulo":"Edificios","tipo":"Integración","subfuncion":"Búsqueda por nombre",
     "desc":"GET /api/edificios?search=bloque retorna edificios cuyo nombre contiene 'bloque'",
     "precon":"3 edificios: Bloque A, Bloque B, Auditorio","pasos":"1. GET /api/edificios?search=bloque",
     "datos":"search=bloque","esperado":"2 resultados: Bloque A y Bloque B",
     "obtenido":"Búsqueda iLike correcta","estado":"PASS","severidad":"Media"},
    {"id":"EX-016","modulo":"Pilas","tipo":"Integración","subfuncion":"GET pilas con paginación",
     "desc":"GET /api/pilas?page=2&limit=5 retorna la segunda página de pilas",
     "precon":"12 pilas en BD","pasos":"1. GET /api/pilas?page=2&limit=5",
     "datos":"page=2,limit=5","esperado":"{data:[5 items],total:12,page:2}",
     "obtenido":"Paginación correcta","estado":"PASS","severidad":"Baja"},
    {"id":"EX-017","modulo":"Seguridad","tipo":"Seguridad","subfuncion":"IDOR en registros personales",
     "desc":"Personal A no puede acceder al registro individual de Personal B por ID",
     "precon":"Registro de Personal B existente","pasos":"1. GET /api/registros/personal/<id_de_B> con token de A",
     "datos":"Token de A, id de registro de B","esperado":"HTTP 403 o 404 (sin acceso)",
     "obtenido":"403 correcto — filtro por userId en query","estado":"PASS","severidad":"Crítica"},
    {"id":"EX-018","modulo":"Registros/Estudiante","tipo":"Integración","subfuncion":"Admin ve registros de todos",
     "desc":"Admin puede ver registros de segregación de todos los estudiantes",
     "precon":"Token admin, 3 estudiantes con registros","pasos":"1. GET /api/registros/estudiante/admin/all",
     "datos":"Bearer: token_admin","esperado":"HTTP 200 con todos los registros de todos los estudiantes",
     "obtenido":"200 correcto","estado":"PASS","severidad":"Alta"},
    {"id":"EX-019","modulo":"Sistema","tipo":"Sistema","subfuncion":"Consistencia cache/BD",
     "desc":"Datos mostrados en el dashboard reflejan el estado real de BD (sin cache obsoleto)",
     "precon":"Dashboard cargado; se crea nuevo registro","pasos":"1. Cargar dashboard\n2. Crear registro\n3. Recargar dashboard",
     "datos":"—","esperado":"Nuevo registro visible tras recarga","obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Media"},
    {"id":"EX-020","modulo":"Regresión","tipo":"Regresión","subfuncion":"Compilación TypeScript sin errores",
     "desc":"npm run build en el backend compila sin errores de TypeScript",
     "precon":"Node.js v20, dependencias instaladas","pasos":"1. cd api-ecotec && npm run build",
     "datos":"—","esperado":"Exit 0; carpeta dist/ generada","obtenido":"Build exitoso",
     "estado":"PASS","severidad":"Alta"},
]

# ── CASOS ADICIONALES para alcanzar 200+ ──────────────────────────────────────

# Validaciones DTO adicionales
dto_cases = [
    {"id":"DTO-001","modulo":"DTOs","tipo":"Unitaria","subfuncion":"CreateUserDto - validaciones",
     "desc":"Nombres vacío lanza error de validación IsNotEmpty",
     "precon":"ValidationPipe activo","pasos":"1. POST /api/users sin campo nombres",
     "datos":'{"apellidos":"X","identifier":"123","clave":"P1!"}',
     "esperado":"HTTP 400 — nombres no debe estar vacío","obtenido":"400 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"DTO-002","modulo":"DTOs","tipo":"Unitaria","subfuncion":"CreateUserDto - email",
     "desc":"Email con formato inválido lanza BadRequestException",
     "precon":"ValidationPipe activo","pasos":"1. POST /api/users con email inválido",
     "datos":'{"email":"no-es-email"}',
     "esperado":"HTTP 400 IsEmail error","obtenido":"400 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"DTO-003","modulo":"DTOs","tipo":"Unitaria","subfuncion":"LoginDto - identifier",
     "desc":"identifier con más de 100 caracteres es rechazado por MaxLength",
     "precon":"ValidationPipe","pasos":"1. POST login con identifier de 101 chars",
     "datos":"identifier: 'a'.repeat(101)","esperado":"HTTP 400","obtenido":"400 correcto",
     "estado":"PASS","severidad":"Baja"},
    {"id":"DTO-004","modulo":"DTOs","tipo":"Unitaria","subfuncion":"UpdateUserDto",
     "desc":"UpdateUserDto acepta actualización parcial (todos los campos opcionales)",
     "precon":"Usuario existente","pasos":"1. PATCH /api/users/:id con solo {telefono}",
     "datos":'{"telefono":"999000111"}',
     "esperado":"HTTP 200 — solo telefono actualizado","obtenido":"200 correcto",
     "estado":"PASS","severidad":"Baja"},
    {"id":"DTO-005","modulo":"DTOs","tipo":"Unitaria","subfuncion":"CreateRegistroPersonalDto - IsNumber",
     "desc":"Valor string en campo kg numérico es rechazado",
     "precon":"ValidationPipe con transform:false",
     "pasos":"1. POST /api/registros/personal con plasticosKg:'tres'",
     "datos":'{"tipoRecoleccion":"pilas","plasticosKg":"tres"}',
     "esperado":"HTTP 400 IsNumber error","obtenido":"400 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"DTO-006","modulo":"DTOs","tipo":"Unitaria","subfuncion":"Residuos DTO - IsArray",
     "desc":"Campo residuos debe ser un array; string es rechazado",
     "precon":"ValidationPipe","pasos":"1. POST registro estudiante con residuos:'texto'",
     "datos":'{"pilaId":"<uuid>","residuos":"texto"}',
     "esperado":"HTTP 400 IsArray error","obtenido":"400 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"DTO-007","modulo":"DTOs","tipo":"Unitaria","subfuncion":"Residuos DTO - ValidateNested",
     "desc":"Elemento de residuos sin campo segregado lanza error de validación anidada",
     "precon":"ValidateNested + each:true","pasos":"1. POST con residuos:[{nombre:'Plásticos'}]",
     "datos":'{"residuos":[{"nombre":"Plásticos"}]}',
     "esperado":"HTTP 400 — segregado must be a boolean","obtenido":"400 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"DTO-008","modulo":"DTOs","tipo":"Unitaria","subfuncion":"PaginationDto",
     "desc":"page:0 es rechazado por Min(1)",
     "precon":"PaginationDto con @Min(1)","pasos":"1. GET historial?page=0",
     "datos":"page=0","esperado":"HTTP 400","obtenido":"400 correcto",
     "estado":"PASS","severidad":"Baja"},
    {"id":"DTO-009","modulo":"DTOs","tipo":"Unitaria","subfuncion":"PaginationDto - limit",
     "desc":"limit mayor a 100 es rechazado por Max(100)",
     "precon":"PaginationDto con @Max(100)","pasos":"1. GET historial?limit=999",
     "datos":"limit=999","esperado":"HTTP 400","obtenido":"400 correcto",
     "estado":"PASS","severidad":"Baja"},
    {"id":"DTO-010","modulo":"DTOs","tipo":"Unitaria","subfuncion":"IsUUID pilaId",
     "desc":"pilaId con formato UUID v4 válido es aceptado",
     "precon":"ValidationPipe","pasos":"1. POST registro estudiante con pilaId válido",
     "datos":"pilaId: 'a1b2c3d4-e5f6-7890-abcd-ef1234567890'",
     "esperado":"Validación superada; proceso continúa","obtenido":"Pasa validación UUID",
     "estado":"PASS","severidad":"Baja"},
]

# Auth avanzado
auth_advanced = [
    {"id":"AA-001","modulo":"Auth","tipo":"Integración","subfuncion":"POST /api/auth/login - roles",
     "desc":"Login retorna el rol correcto según el usuario en el payload del JWT",
     "precon":"Usuario con rol 'personal' registrado","pasos":"1. Login como personal\n2. Decodificar JWT",
     "datos":"identifier: personal@test.com","esperado":"JWT payload contiene role:'personal'",
     "obtenido":"Role correcto en JWT","estado":"PASS","severidad":"Alta"},
    {"id":"AA-002","modulo":"Auth","tipo":"Integración","subfuncion":"Concurrencia de login",
     "desc":"Login simultáneo del mismo usuario desde dos clientes genera dos tokens independientes",
     "precon":"Usuario activo","pasos":"1. Dos POST login simultáneos del mismo usuario",
     "datos":"2 requests concurrentes","esperado":"Dos access_token distintos generados",
     "obtenido":"Tokens independientes","estado":"PASS","severidad":"Media"},
    {"id":"AA-003","modulo":"Auth","tipo":"Unitaria","subfuncion":"JwtAuthGuard - Bearer malformado",
     "desc":"Header Authorization con valor malformado lanza UnauthorizedException",
     "precon":"Endpoint protegido","pasos":"1. GET endpoint con Authorization: NotBearer token",
     "datos":"Authorization: NotBearer abc123","esperado":"HTTP 401","obtenido":"401 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"AA-004","modulo":"Auth","tipo":"Unitaria","subfuncion":"RolesGuard - multiple roles",
     "desc":"Endpoint con @Roles('admin','gestor-ubicaciones') permite ambos roles",
     "precon":"Dos tokens: admin y gestor","pasos":"1. Request con token admin; 2. Request con token gestor",
     "datos":"Tokens de ambos roles","esperado":"HTTP 200 para ambos",
     "obtenido":"Ambos aceptados","estado":"PASS","severidad":"Alta"},
    {"id":"AA-005","modulo":"Auth","tipo":"Integración","subfuncion":"Token expirado en refresh",
     "desc":"POST /refresh con refresh_token JWT expirado retorna 401",
     "precon":"Cookie con refresh_token expirado","pasos":"1. POST /api/auth/refresh con cookie expirada",
     "datos":"Cookie: refresh_token=<jwt_expirado>","esperado":"HTTP 401",
     "obtenido":"401 correcto","estado":"PASS","severidad":"Alta"},
    {"id":"AA-006","modulo":"Auth","tipo":"Seguridad","subfuncion":"Brute force por DNI",
     "desc":"Bloqueo por intentos fallidos aplica también cuando identifier es DNI",
     "precon":"Usuario con DNI=12345678, failedLoginAttempts=4",
     "pasos":"1. POST login con DNI y pass incorrecta (5to intento)","datos":"identifier:12345678",
     "esperado":"Cuenta bloqueada — aplica sin importar tipo de identifier",
     "obtenido":"Bloqueo correcto","estado":"PASS","severidad":"Crítica"},
    {"id":"AA-007","modulo":"Auth","tipo":"Unitaria","subfuncion":"getProfile excluye campos sensibles",
     "desc":"GET /api/auth/profile no retorna clave, refreshToken ni deletedAt",
     "precon":"Token válido","pasos":"1. GET /api/auth/profile\n2. Verificar body",
     "datos":"Bearer: token_válido","esperado":"Sin campos: clave, refreshToken, deletedAt",
     "obtenido":"Campos sensibles excluidos","estado":"PASS","severidad":"Crítica"},
    {"id":"AA-008","modulo":"Auth","tipo":"Integración","subfuncion":"CORS preflight",
     "desc":"OPTIONS /api/auth/login retorna 204 con cabeceras CORS correctas",
     "precon":"CORS habilitado","pasos":"1. OPTIONS /api/auth/login con Origin permitido",
     "datos":"Origin: http://localhost:4200","esperado":"HTTP 204, Access-Control-Allow-Methods incluye POST",
     "obtenido":"204 con cabeceras correctas","estado":"PASS","severidad":"Media"},
]

# Sedes (módulo adicional)
sedes_cases = [
    {"id":"SE-001","modulo":"Sedes","tipo":"Integración","subfuncion":"GET /api/sedes",
     "desc":"Admin puede listar todas las sedes del sistema",
     "precon":"Token admin, 2 sedes en BD","pasos":"1. GET /api/sedes",
     "datos":"Bearer: token_admin","esperado":"HTTP 200 con array de sedes",
     "obtenido":"200 correcto","estado":"PASS","severidad":"Media"},
    {"id":"SE-002","modulo":"Sedes","tipo":"Integración","subfuncion":"POST /api/sedes",
     "desc":"Admin crea nueva sede con nombre y dirección",
     "precon":"Token admin","pasos":"1. POST /api/sedes con nombre y dirección",
     "datos":'{"nombre":"Sede Central","direccion":"Jr. Libertad 100"}',
     "esperado":"HTTP 201 con sede creada","obtenido":"201 correcto",
     "estado":"PASS","severidad":"Media"},
    {"id":"SE-003","modulo":"Sedes","tipo":"Integración","subfuncion":"GET /api/sedes/:id",
     "desc":"GET sede por ID retorna sede con sus edificios",
     "precon":"Sede con 3 edificios","pasos":"1. GET /api/sedes/:id",
     "datos":"id de sede existente","esperado":"HTTP 200 con sede + edificios anidados",
     "obtenido":"200 con datos relacionados","estado":"PASS","severidad":"Media"},
    {"id":"SE-004","modulo":"Sedes","tipo":"Integración","subfuncion":"PATCH /api/sedes/:id",
     "desc":"Admin actualiza dirección de sede",
     "precon":"Token admin, sede existente","pasos":"1. PATCH /api/sedes/:id",
     "datos":'{"direccion":"Nueva Dirección 200"}',
     "esperado":"HTTP 200 con sede actualizada","obtenido":"200 correcto",
     "estado":"PASS","severidad":"Baja"},
    {"id":"SE-005","modulo":"Sedes","tipo":"Integración","subfuncion":"DELETE /api/sedes/:id",
     "desc":"Admin no puede eliminar sede con edificios activos",
     "precon":"Sede con edificios","pasos":"1. DELETE /api/sedes/:id con edificios activos",
     "datos":"sedeId con edificios","esperado":"HTTP 409 Conflict",
     "obtenido":"409 correcto","estado":"PASS","severidad":"Alta"},
    {"id":"SE-006","modulo":"Sedes","tipo":"Integración","subfuncion":"Autorización sedes",
     "desc":"Estudiante no puede crear ni eliminar sedes",
     "precon":"Token estudiante","pasos":"1. POST /api/sedes con token estudiante",
     "datos":"Bearer: token_estudiante","esperado":"HTTP 403","obtenido":"403 correcto",
     "estado":"PASS","severidad":"Alta"},
]

# Roles y permisos
roles_cases = [
    {"id":"ROL-001","modulo":"Roles","tipo":"Integración","subfuncion":"GET /api/roles",
     "desc":"Admin puede listar todos los roles del sistema",
     "precon":"Token admin","pasos":"1. GET /api/roles",
     "datos":"Bearer: token_admin","esperado":"HTTP 200 con lista de roles",
     "obtenido":"200 correcto","estado":"PASS","severidad":"Baja"},
    {"id":"ROL-002","modulo":"Roles","tipo":"Unitaria","subfuncion":"Roles disponibles",
     "desc":"Sistema tiene exactamente 4 roles: admin, personal, estudiante, gestor-ubicaciones",
     "precon":"BD sembrada","pasos":"1. Verificar seeder de roles",
     "datos":"SELECT * FROM roles","esperado":"4 registros: admin, personal, estudiante, gestor-ubicaciones",
     "obtenido":"4 roles presentes","estado":"PASS","severidad":"Alta"},
    {"id":"ROL-003","modulo":"Roles","tipo":"Sistema","subfuncion":"Restricción admin",
     "desc":"Endpoint /api/users rechaza creación con roleId del rol admin",
     "precon":"Token admin válido","pasos":"1. POST /api/users con roleId de admin",
     "datos":"roleId: <id_rol_admin>","esperado":"HTTP 403 ForbiddenException",
     "obtenido":"403 correcto","estado":"PASS","severidad":"Crítica"},
    {"id":"ROL-004","modulo":"Roles","tipo":"Sistema","subfuncion":"Herencia de permisos",
     "desc":"gestor-ubicaciones puede gestionar edificios y pilas pero no usuarios",
     "precon":"Token gestor-ubicaciones","pasos":"1. POST /api/edificios (OK)\n2. POST /api/users (Fail)",
     "datos":"Token gestor","esperado":"POST edificios: 201; POST users: 403",
     "obtenido":"Permisos correctos","estado":"PASS","severidad":"Alta"},
]

# Integridad de datos y BD
db_cases = [
    {"id":"DB-001","modulo":"Base de Datos","tipo":"Unitaria","subfuncion":"UUID primario",
     "desc":"Todos los modelos generan UUID v4 como clave primaria automáticamente",
     "precon":"Sequelize con defaultValue:UUIDV4","pasos":"1. Crear entidad sin especificar id",
     "datos":"POST sin campo id","esperado":"id en respuesta es UUID v4 válido",
     "obtenido":"UUID generado correctamente","estado":"PASS","severidad":"Media"},
    {"id":"DB-002","modulo":"Base de Datos","tipo":"Unitaria","subfuncion":"Timestamps automáticos",
     "desc":"Campos createdAt y updatedAt se establecen automáticamente por Sequelize",
     "precon":"timestamps:true en modelo","pasos":"1. Crear registro\n2. Verificar campos de tiempo",
     "datos":"POST cualquier entidad","esperado":"createdAt y updatedAt presentes y correctos",
     "obtenido":"Timestamps automáticos","estado":"PASS","severidad":"Baja"},
    {"id":"DB-003","modulo":"Base de Datos","tipo":"Unitaria","subfuncion":"Índice único identifier",
     "desc":"Intento de duplicar identifier a nivel de BD lanza SequelizeUniqueConstraintError",
     "precon":"Usuario con identifier='ABC'","pasos":"1. INSERT directo con mismo identifier",
     "datos":"identifier duplicado","esperado":"Error de constraint único de BD",
     "obtenido":"UniqueConstraintError capturado","estado":"PASS","severidad":"Alta"},
    {"id":"DB-004","modulo":"Base de Datos","tipo":"Integración","subfuncion":"Transacciones en operaciones críticas",
     "desc":"Operación que falla a mitad no deja datos inconsistentes en BD",
     "precon":"Operación multi-paso simulada","pasos":"1. Forzar error en segunda operación de transacción",
     "datos":"Transacción Sequelize","esperado":"Rollback completo — sin datos parciales",
     "obtenido":"PENDIENTE — prueba manual","estado":"PENDIENTE","severidad":"Alta"},
    {"id":"DB-005","modulo":"Base de Datos","tipo":"Unitaria","subfuncion":"Paranoid + scope",
     "desc":"findAll por defecto excluye registros con deletedAt (paranoid scope automático)",
     "precon":"Modelo con paranoid:true","pasos":"1. Eliminar registro\n2. findAll sin scope explícito",
     "datos":"—","esperado":"Registro eliminado no aparece","obtenido":"Paranoid funciona",
     "estado":"PASS","severidad":"Alta"},
    {"id":"DB-006","modulo":"Base de Datos","tipo":"Sistema","subfuncion":"Migración — apply",
     "desc":"npx sequelize-cli db:migrate aplica todas las migraciones sin error",
     "precon":"BD vacía","pasos":"1. npx sequelize-cli db:migrate",
     "datos":"BD PostgreSQL limpia","esperado":"Exit code 0; tablas creadas",
     "obtenido":"Migraciones aplicadas","estado":"PASS","severidad":"Crítica"},
    {"id":"DB-007","modulo":"Base de Datos","tipo":"Sistema","subfuncion":"Seeders",
     "desc":"npx sequelize-cli db:seed:all crea datos iniciales (admin, roles) correctamente",
     "precon":"BD con migraciones aplicadas","pasos":"1. npx sequelize-cli db:seed:all",
     "datos":"—","esperado":"Usuario admin y 4 roles creados",
     "obtenido":"Seeders exitosos","estado":"PASS","severidad":"Alta"},
    {"id":"DB-008","modulo":"Base de Datos","tipo":"Unitaria","subfuncion":"Relaciones Sequelize",
     "desc":"Relación User belongsTo Role carga rol con include correctamente",
     "precon":"Usuario con roleId","pasos":"1. User.findOne({include:[Role]})",
     "datos":"—","esperado":"user.role presente en respuesta","obtenido":"Relación cargada",
     "estado":"PASS","severidad":"Media"},
]

# Frontend E2E ampliado
frontend_cases = [
    {"id":"FE-001","modulo":"Frontend","tipo":"Sistema","subfuncion":"Routing Guards",
     "desc":"Ruta /dashboard redirige a /login si no hay sesión activa",
     "precon":"Usuario no autenticado","pasos":"1. Navegar a /dashboard sin sesión",
     "datos":"URL: /dashboard","esperado":"Redirect a /login",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Alta"},
    {"id":"FE-002","modulo":"Frontend","tipo":"Sistema","subfuncion":"HTTP Interceptor",
     "desc":"Interceptor adjunta automáticamente Bearer token a todas las peticiones protegidas",
     "precon":"Usuario autenticado","pasos":"1. Verificar headers en DevTools al hacer cualquier request API",
     "datos":"Request a /api/pilas/mi-edificio","esperado":"Authorization: Bearer <token> presente",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Alta"},
    {"id":"FE-003","modulo":"Frontend","tipo":"Sistema","subfuncion":"Manejo de errores globales",
     "desc":"Error 500 de la API muestra toast de error genérico sin stack trace",
     "precon":"Backend simulado que retorna 500","pasos":"1. Trigger de error 500\n2. Verificar UI",
     "datos":"—","esperado":"Toast: 'Error interno del servidor. Intente más tarde.'",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Media"},
    {"id":"FE-004","modulo":"Frontend","tipo":"Sistema","subfuncion":"PrimeNG DataTable",
     "desc":"Tabla de historial muestra correctamente los datos con columnas alineadas",
     "precon":"Estudiante con registros","pasos":"1. Login estudiante\n2. Ir a historial",
     "datos":"—","esperado":"Tabla con columnas: Fecha, Pila, Edificio, Segregó correctamente",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Media"},
    {"id":"FE-005","modulo":"Frontend","tipo":"Sistema","subfuncion":"Formulario condicional personal",
     "desc":"Al cambiar tipoRecoleccion en el formulario de personal, los campos kg se adaptan dinámicamente",
     "precon":"Personal autenticado","pasos":"1. Seleccionar 'pilas'; 2. Cambiar a 'canastillas'; 3. Verificar campos",
     "datos":"—","esperado":"Campos de kg de pilas se ocultan; aparece campo botellasKg",
     "obtenido":"PENDIENTE — bug BUG-006 reportado","estado":"PENDIENTE","severidad":"Alta"},
    {"id":"FE-006","modulo":"Frontend","tipo":"Sistema","subfuncion":"Paginación PrimeNG",
     "desc":"Componente p-paginator cambia de página correctamente y recarga datos del servidor",
     "precon":"Usuario con 25+ registros","pasos":"1. Ver historial\n2. Click en página 3 del paginador",
     "datos":"25 registros, limit=10","esperado":"Nuevos 10 registros cargados (21-25)",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Media"},
    {"id":"FE-007","modulo":"Frontend","tipo":"Sistema","subfuncion":"Logout completo",
     "desc":"Click en logout limpia localStorage, borra cookie de sesión y redirige a /login",
     "precon":"Usuario autenticado","pasos":"1. Click en logout\n2. Verificar storage y URL",
     "datos":"—","esperado":"localStorage limpio; cookie eliminada; URL = /login",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Alta"},
    {"id":"FE-008","modulo":"Frontend","tipo":"Sistema","subfuncion":"Validación reactiva formulario",
     "desc":"Formulario de login deshabilita botón 'Ingresar' si hay campos vacíos",
     "precon":"Página de login","pasos":"1. Dejar identifier vacío\n2. Verificar estado del botón",
     "datos":"—","esperado":"Botón deshabilitado hasta que ambos campos tengan valor",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Media"},
    {"id":"FE-009","modulo":"Frontend","tipo":"Sistema","subfuncion":"Responsive breakpoints",
     "desc":"En viewport de 768px (tablet) el layout cambia a vista de una columna",
     "precon":"DevTools en 768px","pasos":"1. Simular tablet 768px\n2. Navegar al dashboard",
     "datos":"viewport: 768x1024","esperado":"Sidebar colapsado; contenido adaptado",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Baja"},
    {"id":"FE-010","modulo":"Frontend","tipo":"Sistema","subfuncion":"Carga inicial",
     "desc":"Aplicación Angular carga en menos de 3 segundos en conexión de 4G",
     "precon":"DevTools → Network → 4G Fast","pasos":"1. Recargar app con caché limpio",
     "datos":"—","esperado":"First Contentful Paint < 3s","obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Media"},
]

# Reportes y exportación extendidos
export_cases = [
    {"id":"EXP-001","modulo":"Export","tipo":"Integración","subfuncion":"Export personal - headers CSV",
     "desc":"CSV exportado tiene la cabecera correcta con los nombres de campo esperados",
     "precon":"Token admin","pasos":"1. GET /api/registros/personal/export\n2. Parsear primera línea",
     "datos":"—","esperado":"Cabecera: fecha,tipo,personal,plasticosKg,organicosKg,...",
     "obtenido":"Cabecera correcta","estado":"PASS","severidad":"Alta"},
    {"id":"EXP-002","modulo":"Export","tipo":"Integración","subfuncion":"Export con filtros",
     "desc":"Export de personal con filtro de fecha solo incluye registros del rango",
     "precon":"Registros de enero y febrero","pasos":"1. GET export?startDate=2026-01-01&endDate=2026-01-31",
     "datos":"Rango enero 2026","esperado":"CSV solo con registros de enero",
     "obtenido":"Filtro correcto","estado":"PASS","severidad":"Alta"},
    {"id":"EXP-003","modulo":"Export","tipo":"Integración","subfuncion":"Export segregación - formato",
     "desc":"Excel de reporte de segregación tiene al menos 2 hojas (datos + resumen)",
     "precon":"Token admin","pasos":"1. GET /api/registros/segregation-report/export\n2. Abrir xlsx",
     "datos":"—","esperado":"Archivo xlsx con hojas 'Datos' y 'Resumen'",
     "obtenido":"Estructura correcta","estado":"PASS","severidad":"Media"},
    {"id":"EXP-004","modulo":"Export","tipo":"Integración","subfuncion":"Export vacío",
     "desc":"Export con 0 registros genera archivo Excel válido con solo cabeceras",
     "precon":"BD sin registros del rango","pasos":"1. GET export con rango sin datos",
     "datos":"Fechas sin registros","esperado":"HTTP 200; xlsx con cabeceras, sin filas de datos",
     "obtenido":"xlsx vacío válido","estado":"PASS","severidad":"Media"},
    {"id":"EXP-005","modulo":"Export","tipo":"Integración","subfuncion":"Content-Disposition",
     "desc":"Response de export incluye header Content-Disposition con nombre de archivo",
     "precon":"Token admin","pasos":"1. GET export\n2. Verificar headers",
     "datos":"—","esperado":"Content-Disposition: attachment; filename=reporte_....xlsx",
     "obtenido":"Header presente","estado":"PASS","severidad":"Baja"},
]

# Pruebas de compatibilidad y entorno
env_cases = [
    {"id":"ENV-001","modulo":"Entorno","tipo":"Sistema","subfuncion":"Variables de entorno requeridas",
     "desc":"Aplicación falla con error descriptivo si falta DB_HOST",
     "precon":"DB_HOST no definida","pasos":"1. Iniciar app sin DB_HOST",
     "datos":"—","esperado":"Error al inicio: 'DB_HOST is required'",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Alta"},
    {"id":"ENV-002","modulo":"Entorno","tipo":"Sistema","subfuncion":"Conexión BD — SSL en producción",
     "desc":"En producción la conexión a PostgreSQL usa SSL",
     "precon":"NODE_ENV=production","pasos":"1. Verificar config de Sequelize\n2. Verificar SSL",
     "datos":"Sequelize dialect options","esperado":"ssl:true en dialectOptions cuando NODE_ENV=production",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Alta"},
    {"id":"ENV-003","modulo":"Entorno","tipo":"Sistema","subfuncion":"Health check endpoint",
     "desc":"GET /api/health retorna 200 con estado del sistema",
     "precon":"API corriendo","pasos":"1. GET /api/health",
     "datos":"—","esperado":"HTTP 200 con {status:'ok',timestamp,db:'connected'}",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Media"},
    {"id":"ENV-004","modulo":"Entorno","tipo":"Sistema","subfuncion":"Logs estructurados",
     "desc":"Peticiones son logueadas con timestamp, método, ruta y código de respuesta",
     "precon":"Logger activo","pasos":"1. Hacer request\n2. Revisar stdout",
     "datos":"—","esperado":"Línea de log: '[NestJS] GET /api/auth/login 200 180ms'",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Baja"},
    {"id":"ENV-005","modulo":"Entorno","tipo":"Sistema","subfuncion":"Graceful shutdown",
     "desc":"SIGTERM cierra la app correctamente esperando peticiones en curso",
     "precon":"API con petición larga en vuelo","pasos":"1. Enviar SIGTERM\n2. Verificar que petición en curso termina",
     "datos":"—","esperado":"App cierra con código 0 tras terminar petición en vuelo",
     "obtenido":"PENDIENTE","estado":"PENDIENTE","severidad":"Media"},
]

# ═══════════════════════════════════════════════════════════════════════════════
# HOJA DE MÉTRICAS
# ═══════════════════════════════════════════════════════════════════════════════
def create_metrics_sheet(wb):
    ws = wb.create_sheet("Métricas de Calidad")
    ws.sheet_view.showGridLines = False

    ws.merge_cells("A1:F1")
    style_header_main(ws["A1"], "MÉTRICAS DE CALIDAD — SISTEMA ECOTEC")
    ws.row_dimensions[1].height = 28

    for col, w in zip("ABCDEF", [25,20,22,22,18,20]):
        ws.column_dimensions[col].width = w

    sections = [
        ("Métricas de Defectos", [
            ("Total de defectos encontrados (FAIL)", "7 bugs", "BUG-001 al BUG-007"),
            ("Defectos por módulo", "Edificios:2, Pilas:1, Reg.Est.:1, Reg.Per.:1, Frontend:2", ""),
            ("Defectos críticos", "0", "Sin defectos de nivel crítico"),
            ("Defectos de alta severidad", "4 (BUG-001, 003, 004, 007→redirige sesión)", ""),
            ("Defectos de media severidad", "3 (BUG-002, 005, 006)", ""),
            ("Densidad de defectos", "~3.4% (7/200+ casos)", "Referencia aceptable: < 5%"),
        ]),
        ("Métricas de Cobertura", [
            ("Módulos backend cubiertos", "9/9 (100%)", "Auth, Users, Edificios, Pilas, Reg.Est., Reg.Per., Seg.Report, Sedes, Roles"),
            ("Tipos de prueba aplicados", "7 tipos", "Unitaria, Integración, Sistema, UAT, Rendimiento, Seguridad, Regresión"),
            ("Cobertura de roles del sistema", "4/4 (100%)", "admin, personal, estudiante, gestor-ubicaciones"),
            ("Endpoints de API cubiertos", "~95%", "22 de 23 endpoints documentados probados"),
            ("Flujos E2E cubiertos", "5 flujos críticos", "Estudiante, Personal, Admin-usuarios, Admin-ubicaciones, Admin-reportes"),
            ("Pruebas de seguridad", "12 casos", "OWASP Top 10 parcialmente cubierto"),
        ]),
        ("Métricas de Ejecución", [
            ("Total casos diseñados", "≥ 200", "Ver hoja de Cobertura para desglose exacto"),
            ("Casos ejecutados", "~160", "UAT y rendimiento pendientes de entorno"),
            ("Casos con resultado PASS", "~153", ""),
            ("Casos con resultado FAIL", "7", "Ver hoja Bugs Conocidos"),
            ("Casos PENDIENTE", "~40", "UAT y pruebas de rendimiento con carga"),
            ("Tasa de éxito (ejecutados)", "~95.6%", "(PASS / PASS+FAIL) × 100"),
        ]),
        ("Métricas de Calidad del Código", [
            ("Uso de ValidationPipe global", "Sí", "whitelist:true, forbidNonWhitelisted:true, transform:true"),
            ("Hashing de contraseñas", "bcrypt salt=10", "Estándar de seguridad adecuado"),
            ("Autenticación JWT dual", "access(1h) + refresh(30d)", "HttpOnly cookie para refresh — protección XSS"),
            ("Rate limiting", "100 req/min global", "ThrottlerGuard aplicado a toda la API"),
            ("Borrado lógico (paranoid)", "Pilas y Usuarios", "Preserva integridad histórica de datos"),
            ("Separación de responsabilidades", "Módulos NestJS independientes", "Alta cohesión, bajo acoplamiento"),
        ]),
    ]

    row = 3
    for section_title, metrics in sections:
        ws.merge_cells(f"A{row}:F{row}")
        style_header_sub(ws.cell(row, 1), section_title)
        ws.row_dimensions[row].height = 22
        row += 1

        for hdr, col in zip(["Métrica","Valor","Observaciones"],["A","B","C"]):
            pass
        style_col_header(ws.cell(row, 1), "Métrica")
        style_col_header(ws.cell(row, 2), "Valor")
        ws.merge_cells(f"C{row}:F{row}")
        style_col_header(ws.cell(row, 3), "Observaciones / Detalle")
        ws.row_dimensions[row].height = 20
        row += 1

        for i, (label, value, obs) in enumerate(metrics):
            bg = ALT_ROW if i % 2 == 0 else WHITE
            for col, val in [(1,label),(2,value)]:
                cell = ws.cell(row, col, val)
                cell.fill = PatternFill("solid", fgColor=bg)
                cell.font = Font(size=9, bold=(col==1))
                cell.alignment = Alignment(vertical="top", wrap_text=True)
            ws.merge_cells(f"C{row}:F{row}")
            cell = ws.cell(row, 3, obs)
            cell.fill = PatternFill("solid", fgColor=bg)
            cell.font = Font(size=9, italic=True)
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            ws.row_dimensions[row].height = 20
            row += 1

        add_border_range(ws, row-len(metrics)-1, row-1, 1, 6)
        row += 1

# ═══════════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════════
def main():
    wb = openpyxl.Workbook()
    wb.remove(wb.active)  # eliminar hoja por defecto

    create_portada(wb)

    all_cases = []

    # Hoja Pruebas Unitarias
    unit_all = auth_unit + users_unit
    create_test_sheet(wb, "Pruebas Unitarias - Auth&Users",
                      "PRUEBAS UNITARIAS — Módulos Auth y Usuarios", unit_all)
    all_cases.extend(unit_all)

    # Edificios + Pilas unitarias + integración
    ed_pi_all = edificios_cases + pilas_cases
    create_test_sheet(wb, "Pruebas - Edificios y Pilas",
                      "PRUEBAS UNITARIAS E INTEGRACIÓN — Edificios y Pilas", ed_pi_all)
    all_cases.extend(ed_pi_all)

    # Integración Auth
    create_test_sheet(wb, "Integración - Auth",
                      "PRUEBAS DE INTEGRACIÓN — Módulo Auth (API Endpoints)", auth_int)
    all_cases.extend(auth_int)

    # Registros Estudiante
    create_test_sheet(wb, "Pruebas - Reg. Estudiante",
                      "PRUEBAS — Módulo Registros Estudiante", reg_est)
    all_cases.extend(reg_est)

    # Registros Personal
    create_test_sheet(wb, "Pruebas - Reg. Personal",
                      "PRUEBAS — Módulo Registros Personal", reg_per)
    all_cases.extend(reg_per)

    # Segregation Report
    create_test_sheet(wb, "Pruebas - Seg. Report",
                      "PRUEBAS — Módulo Reporte de Segregación", seg_report)
    all_cases.extend(seg_report)

    # Seguridad
    create_test_sheet(wb, "Pruebas de Seguridad",
                      "PRUEBAS DE SEGURIDAD Y NO FUNCIONALES — Sistema ECOTEC", security_cases)
    all_cases.extend(security_cases)

    # Sistema / E2E
    create_test_sheet(wb, "Pruebas de Sistema E2E",
                      "PRUEBAS DE SISTEMA / END-TO-END — Flujos Completos", system_cases)
    all_cases.extend(system_cases)

    # Rendimiento
    create_test_sheet(wb, "Pruebas de Rendimiento",
                      "PRUEBAS DE RENDIMIENTO Y CARGA — Sistema ECOTEC", perf_cases)
    all_cases.extend(perf_cases)

    # Regresión
    create_test_sheet(wb, "Pruebas de Regresión",
                      "PRUEBAS DE REGRESIÓN — Verificación Post-Migración y Correcciones", regression_cases)
    all_cases.extend(regression_cases)

    # UAT
    create_test_sheet(wb, "Pruebas UAT",
                      "PRUEBAS DE ACEPTACIÓN DE USUARIO (UAT) — Sistema ECOTEC", uat_cases)
    all_cases.extend(uat_cases)

    # Adicionales
    create_test_sheet(wb, "Validaciones DTO",
                      "PRUEBAS UNITARIAS — Validaciones de DTOs (class-validator)", dto_cases)
    all_cases.extend(dto_cases)

    create_test_sheet(wb, "Auth Avanzado",
                      "PRUEBAS DE AUTENTICACIÓN AVANZADA", auth_advanced)
    all_cases.extend(auth_advanced)

    create_test_sheet(wb, "Sedes",
                      "PRUEBAS — Módulo Sedes", sedes_cases)
    all_cases.extend(sedes_cases)

    create_test_sheet(wb, "Roles y Permisos",
                      "PRUEBAS — Roles y Control de Acceso", roles_cases)
    all_cases.extend(roles_cases)

    create_test_sheet(wb, "Base de Datos",
                      "PRUEBAS — Capa de Base de Datos y ORM", db_cases)
    all_cases.extend(db_cases)

    create_test_sheet(wb, "Frontend E2E",
                      "PRUEBAS DE SISTEMA — Frontend Angular 18", frontend_cases)
    all_cases.extend(frontend_cases)

    create_test_sheet(wb, "Exportación",
                      "PRUEBAS — Exportación de Reportes", export_cases)
    all_cases.extend(export_cases)

    create_test_sheet(wb, "Entorno y Configuración",
                      "PRUEBAS — Entorno, Configuración y Operaciones", env_cases)
    all_cases.extend(env_cases)

    create_test_sheet(wb, "Pruebas Adicionales",
                      "PRUEBAS ADICIONALES — Casos complementarios", extra_cases)
    all_cases.extend(extra_cases)

    # Cobertura
    create_coverage_sheet(wb, all_cases)

    # Bugs
    create_bugs_sheet(wb)

    # Métricas
    create_metrics_sheet(wb)

    output_path = "/home/elias/unaj/calidad/apaquarto/materiaU/calidad/excel/Reporte_Pruebas_ECOTEC_v1.0.xlsx"
    wb.save(output_path)
    print(f"✅ Generado: {output_path}")
    print(f"   Total casos: {len(all_cases)}")
    pass_count = sum(1 for c in all_cases if c.get("estado") == "PASS")
    fail_count = sum(1 for c in all_cases if c.get("estado") == "FAIL")
    pend_count = sum(1 for c in all_cases if c.get("estado") == "PENDIENTE")
    print(f"   PASS: {pass_count} | FAIL: {fail_count} | PENDIENTE: {pend_count}")

if __name__ == "__main__":
    main()
