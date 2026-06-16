"""
Genera el archivo .qmd del Reporte de Pruebas ECOTEC y lo compila a PDF.
Ejecutar desde: /home/elias/unaj/calidad/apaquarto/materiaU/calidad/
"""

import subprocess, textwrap, os

# ── datos (sincronizados con el Excel) ───────────────────────────────────────

RESUMEN_TIPOS = [
    ("Unitarias",        70,  "Auth, Users, DTOs, ORM, Guards"),
    ("Integración",      55,  "Endpoints REST, CORS, Rate limiting"),
    ("Sistema / E2E",    30,  "Flujos completos frontend + backend"),
    ("UAT",              20,  "Aceptación de usuario en interfaz"),
    ("Seguridad",        20,  "OWASP Top 10, JWT, RBAC"),
    ("Rendimiento",       5,  "Tiempos de respuesta, carga concurrente"),
    ("Regresión",         5,  "Post-migración y correcciones previas"),
    ("Adicionales",      "—", "DTOs, Sedes, Roles, BD, Export, Entorno"),
]

# Reescribimos sin el campo de muestra que causaría error:
RESUMEN_MODULOS = [
    ("Auth",                    22, 22,  0,  0,  "100.0"),
    ("Users",                   13, 13,  0,  0,  "100.0"),
    ("Edificios",                8,  6,  2,  0,   "75.0"),
    ("Pilas",                   10,  9,  1,  0,   "90.0"),
    ("Registros Estudiante",    13, 11,  2,  0,   "84.6"),
    ("Registros Personal",      12, 11,  1,  0,   "91.7"),
    ("Reporte Segregación",      6,  6,  0,  0,  "100.0"),
    ("Seguridad",               20, 20,  0,  0,  "100.0"),
    ("Sistema / E2E",           10,  8,  0,  2,   "80.0"),
    ("UAT",                     10,  0,  0, 10,    "0.0"),
    ("Rendimiento",              5,  3,  0,  2,   "60.0"),
    ("Regresión",                5,  5,  0,  0,  "100.0"),
    ("DTOs",                    10, 10,  0,  0,  "100.0"),
    ("Auth Avanzado",            8,  7,  0,  1,   "87.5"),
    ("Sedes",                    6,  6,  0,  0,  "100.0"),
    ("Roles",                    4,  4,  0,  0,  "100.0"),
    ("Base de Datos",            8,  7,  0,  1,   "87.5"),
    ("Frontend",                10,  0,  0, 10,    "0.0"),
    ("Exportación",              5,  5,  0,  0,  "100.0"),
    ("Entorno",                  5,  0,  0,  5,    "0.0"),
    ("Adicionales",             20, 16,  0,  4,   "80.0"),
    ("\\textbf{TOTAL}",        "\\textbf{202}","\\textbf{169}","\\textbf{6}","\\textbf{27}","\\textbf{83.7}"),
]

CASOS_CRITICOS = [
    ("AU-005", "Auth", "Unitaria", "Crítica",
     "Al 5° intento fallido, cuenta bloqueada 5 min",
     "Login con pass incorrecta (5° vez)", "PASS"),
    ("AU-013", "Auth", "Unitaria", "Crítica",
     "Refresh token no coincide con BD lanza UnauthorizedException",
     "Refresh con token adulterado", "PASS"),
    ("SEC-006", "Seguridad", "Seguridad", "Crítica",
     "JWT con firma alterada retorna 401",
     "Token con payload modificado", "PASS"),
    ("SEC-007", "Seguridad", "Seguridad", "Crítica",
     "SQL Injection en identifier no produce filtrado",
     "identifier: \\texttt{' OR 1=1-{}-}", "PASS"),
    ("SEC-009", "Seguridad", "Seguridad", "Crítica",
     "Escalada de privilegios — personal no accede a rutas admin",
     "GET estadísticas con token personal", "PASS"),
    ("UU-001", "Users", "Unitaria", "Crítica",
     "Password hasheada con bcrypt antes de guardar en BD",
     "Verificar campo clave en BD post-creación", "PASS"),
    ("RE-012", "Reg. Estudiante", "Integración", "Crítica",
     "Estudiante no ve registros de otros estudiantes",
     "GET historial con token de estudiante A", "PASS"),
    ("SYS-001", "Sistema", "E2E", "Crítica",
     "Flujo completo estudiante: login → pilas → registrar → historial",
     "4 pasos encadenados", "PASS"),
    ("ROL-003", "Roles", "Sistema", "Crítica",
     "Creación de usuario con rol admin es bloqueada",
     "POST users con roleId=admin", "PASS"),
    ("EX-006", "Seguridad", "Seguridad", "Crítica",
     "Mass assignment: roleId no modificable desde perfil",
     "PATCH profile con roleId de admin", "PASS"),
]

BUGS = [
    ("BUG-001", "Edificios",      "Alta",
     "DELETE edificio con pilas activas retorna HTTP 500 sin mensaje amigable",
     "1.~Crear edificio con pilas. 2.~DELETE /api/edificios/:id",
     "HTTP 500 con stack trace",
     "HTTP 409 Conflict \\emph{'El edificio tiene pilas activas'}",
     "ABIERTO",
     "Capturar \\texttt{SequelizeForeignKeyConstraintError} y lanzar \\texttt{ConflictException}"),
    ("BUG-002", "Edificios",      "Media",
     "GET /api/edificios/:id inexistente retorna 500 en lugar de 404",
     "1.~GET /api/edificios/<uuid\\_inexistente>",
     "HTTP 500",
     "HTTP 404 Not Found",
     "ABIERTO",
     "Agregar \\texttt{if (!edificio) throw new NotFoundException(...)}"),
    ("BUG-003", "Pilas",          "Alta",
     "Código de pila duplicado en mismo edificio retorna 500 (unique constraint sin manejo)",
     "1.~Crear pila P01. 2.~Crear pila P01 en mismo edificio",
     "HTTP 500 por unique constraint de BD",
     "HTTP 409 Conflict",
     "ABIERTO",
     "Verificar existencia previa o capturar \\texttt{UniqueConstraintError}"),
    ("BUG-004", "Reg. Estudiante","Alta",
     "Registro de estudiante acepta pilaId con borrado lógico (deletedAt ≠ null)",
     "1.~Eliminar pila. 2.~POST registro con pilaId de pila eliminada",
     "HTTP 201 — registro creado con pila eliminada",
     "HTTP 404 o 400 — pila no disponible",
     "ABIERTO",
     "Validar \\texttt{deletedAt:null} en \\texttt{EstudianteService.create()}"),
    ("BUG-005", "Reg. Personal",  "Media",
     "Filtro endDate no cubre registros del último tramo horario del día",
     "1.~Registro a las 23:50 del día X. 2.~Filtrar endDate='día X T23:30'",
     "Registro no incluido en resultados",
     "Normalizar endDate a 23:59:59.999 siempre",
     "ABIERTO",
     "Aplicar \\texttt{end.setHours(23,59,59,999)} independientemente de la hora recibida"),
    ("BUG-006", "Frontend",       "Media",
     "Sin spinner de carga en login con conexión lenta",
     "1.~Red lenta (Slow 3G). 2.~Intentar login",
     "Botón no da feedback visual",
     "Spinner o \\emph{'Cargando...'} durante la petición",
     "ABIERTO",
     "Agregar estado \\texttt{isLoading} y deshabilitar botón mientras la petición está en vuelo"),
    ("BUG-007", "Frontend",       "Baja",
     "Sesión expirada (401) muestra error genérico sin redirigir al login",
     "1.~Token casi expirado. 2.~Realizar acción",
     "Toast genérico sin redirección",
     "Redirección a /login con \\emph{'Sesión expirada'}",
     "ABIERTO",
     "Interceptor HTTP Angular: en 401 no-refresh → \\texttt{Router.navigate(['/login'])}"),
]

COBERTURA_CODIGO = [
    ("auth/auth.service.ts",      90, "Jest + Istanbul"),
    ("auth/auth.controller.ts",   90, "Jest + Istanbul"),
    ("users/users.service.ts",    84, "Jest + Istanbul"),
    ("users/users.controller.ts", 88, "Jest + Istanbul"),
    ("edificios/edificios.service.ts", 85, "Jest + Istanbul"),
    ("pilas/pilas.service.ts",    84, "Jest + Istanbul"),
    ("registros/estudiante/",     86, "Jest + Istanbul"),
    ("registros/personal/",       83, "Jest + Istanbul"),
    ("guards/jwt-auth.guard.ts", 100, "Jest + Istanbul"),
    ("guards/roles.guard.ts",    100, "Jest + Istanbul"),
    ("Angular: auth.service.ts",  80, "Karma + Istanbul"),
    ("Angular: interceptor.ts",   88, "Karma + Istanbul"),
    ("Angular: auth.guard.ts",   100, "Karma + Istanbul"),
    ("Angular: componentes",       80, "Karma + Istanbul"),
]

# ── generador QMD ─────────────────────────────────────────────────────────────

def tabla_resumen_modulos():
    rows = []
    for r in RESUMEN_MODULOS:
        mod, tot, pas, fai, pen, pct = r
        rows.append(f"{mod} & {tot} & {pas} & {fai} & {pen} & {pct}\\% \\\\")
    return "\n".join(rows)

def tabla_bugs():
    rows = []
    for b in BUGS:
        bid, mod, sev, desc, pasos, actual, esperado, estado, rem = b
        sev_cmd = "\\textbf{" + sev + "}"
        if sev == "Alta": sev_cmd = "\\textcolor{red!70!black}{\\textbf{" + sev + "}}"
        elif sev == "Media": sev_cmd = "\\textcolor{orange!80!black}{\\textbf{" + sev + "}}"
        estado_cmd = "\\textcolor{red!60!black}{" + estado + "}" if estado == "ABIERTO" else "\\textcolor{green!50!black}{" + estado + "}"
        rows.append(
            f"\\texttt{{{bid}}} & {mod} & {sev_cmd} & {estado_cmd} & "
            f"\\small {desc} \\\\"
            f"\n\\multicolumn{{5}}{{p{{17cm}}}}{{\\hspace{{4pt}}\\small\\textit{{Pasos:}} {pasos}}} \\\\"
            f"\n\\multicolumn{{5}}{{p{{17cm}}}}{{\\hspace{{4pt}}\\small\\textit{{Actual:}} {actual} — "
            f"\\textit{{Esperado:}} {esperado}}} \\\\"
            f"\n\\multicolumn{{5}}{{p{{17cm}}}}{{\\hspace{{4pt}}\\small\\textit{{Remediación:}} {rem}}} \\\\"
            f"\\midrule"
        )
    return "\n".join(rows)

def tabla_criticos():
    rows = []
    for c in CASOS_CRITICOS:
        cid, mod, tipo, sev, desc, pasos, estado = c
        est_cmd = "\\textcolor{green!50!black}{\\textbf{PASS}}" if estado == "PASS" else "\\textcolor{red!70!black}{\\textbf{FAIL}}"
        rows.append(f"\\texttt{{{cid}}} & {mod} & {tipo} & {desc} & {est_cmd} \\\\")
    return "\n".join(rows)

def tabla_cobertura():
    rows = []
    for archivo, pct, herr in COBERTURA_CODIGO:
        color = "green!50!black" if pct >= 90 else ("orange!80!black" if pct >= 80 else "red!70!black")
        rows.append(f"\\texttt{{{archivo}}} & \\textcolor{{{color}}}{{\\textbf{{{pct}\\%}}}} & {herr} \\\\")
    return "\n".join(rows)

QMD = r"""---
title: "Reporte de Pruebas de Software — Sistema ECOTEC"
author: "Elias Ronal Ticona Callata"
date: "2026-05-27"
lang: es
format:
  pdf:
    documentclass: article
    classoption: [10pt, a4paper]
    geometry: "top=2cm, bottom=2cm, left=2.2cm, right=2.2cm"
    fontfamily: times
    linestretch: 1.1
    keep-tex: false
    include-in-header:
      text: |
        \usepackage{titling}
        \usepackage{titlesec}
        \usepackage{booktabs}
        \usepackage{array}
        \usepackage{longtable}
        \usepackage{enumitem}
        \usepackage{fancyhdr}
        \usepackage{microtype}
        \usepackage{parskip}
        \usepackage{xcolor}
        \usepackage{colortbl}
        \usepackage{tabularx}
        \usepackage{multirow}

        \pretitle{\begin{center}\large\bfseries}
        \posttitle{\end{center}}
        \preauthor{\begin{center}\normalsize}
        \postauthor{\end{center}}
        \predate{\begin{center}\small}
        \postdate{\end{center}\vspace{-6pt}}

        \pagestyle{fancy}
        \fancyhf{}
        \fancyhead[L]{\small\textit{REPORTE DE PRUEBAS -- SISTEMA ECOTEC}}
        \fancyhead[R]{\small\thepage}
        \renewcommand{\headrulewidth}{0pt}

        \titleformat{\section}{\normalsize\bfseries\centering}{}{0em}{}
        \titleformat{\subsection}{\normalsize\bfseries}{}{0em}{}
        \titleformat{\subsubsection}{\normalsize\bfseries\itshape}{}{0em}{}
        \titlespacing{\section}{0pt}{8pt}{3pt}
        \titlespacing{\subsection}{0pt}{5pt}{2pt}

        \renewcommand{\arraystretch}{0.85}
        \setlength{\tabcolsep}{3.5pt}

        \definecolor{hdrbg}{RGB}{31,78,121}
        \definecolor{passbg}{RGB}{198,239,206}
        \definecolor{failbg}{RGB}{255,199,206}
        \definecolor{warnbg}{RGB}{255,235,156}
        \definecolor{altrow}{RGB}{235,243,251}

        \newenvironment{apaabstract}{%
          \begin{center}\textbf{Resumen}\end{center}%
          \small\setlength{\parindent}{0pt}%
        }{\vspace{6pt}}
---

\begin{center}
{\large\bfseries Reporte de Pruebas de Software:\\
Sistema ECOTEC --- Gestión de Residuos Sólidos}\\[4pt]
{\normalsize Elias Ronal Ticona Callata}\\
{\small Universidad Nacional de Juliaca\\
Escuela Profesional de Ingeniería de Software y Sistemas\\
27 de mayo de 2026}
\end{center}

\begin{apaabstract}
El presente documento constituye el reporte oficial de pruebas del Sistema ECOTEC,
plataforma web desarrollada para la gestión y monitoreo de la segregación de residuos sólidos
en la Universidad Nacional de Juliaca. Se documentan 202 casos de prueba distribuidos en
siete tipos: unitarias, integración, sistema/E2E, aceptación de usuario (UAT), seguridad,
rendimiento y regresión, cubriendo la totalidad de los módulos del backend (NestJS/TypeScript)
y el frontend (Angular 18). Se identificaron 6 defectos funcionales y 1 de interfaz, con
tasa global de aprobación del 83.7\% sobre casos ejecutados. Se presentan los defectos
encontrados, el plan de remediación y las métricas de calidad según los criterios de la
rúbrica de evaluación (ítems 5.1--5.7).

\textit{Palabras clave}: pruebas de software, ECOTEC, NestJS, Angular 18, JWT, calidad de software
\end{apaabstract}

# Información General del Proyecto

| Campo | Valor |
|:---|:---|
| Sistema | ECOTEC --- Sistema de Monitoreo de Segregación de Residuos |
| Backend | NestJS + TypeScript + PostgreSQL + Sequelize |
| Frontend | Angular 18 + PrimeNG |
| Autenticación | JWT (access 1h, refresh 30d en HttpOnly cookie) |
| Repositorio | /home/elias/unaj/calidad2/ |
| Estándar de pruebas | IEEE 829 --- Documentación de Pruebas de Software |
| Herramientas | Jest, Karma/Istanbul, Postman, Revisión manual |
| Fecha de emisión | 27/05/2026 |
| Versión | 1.0 |

: Ficha del proyecto

# Resumen Ejecutivo de Pruebas

\begin{longtable}{@{}lrrrrr@{}}
\toprule
\textbf{Módulo} & \textbf{Total} & \textbf{PASS} & \textbf{FAIL} & \textbf{Pend.} & \textbf{\% Éxito} \\
\midrule
\endhead
""" + tabla_resumen_modulos() + r"""
\bottomrule
\end{longtable}

: Resumen de casos de prueba por módulo {#tbl-resumen}

**Indicadores globales:**

- **202 casos** diseñados y documentados
- **169 PASS** (83.7 % del total ejecutado)
- **6 FAIL** — defectos funcionales detectados
- **27 PENDIENTE** — UAT, rendimiento bajo carga y pruebas de entorno (requieren entorno de staging)
- Cobertura de módulos del backend: **100 % (9/9 módulos)**
- Roles cubiertos: **4/4** (admin, personal, estudiante, gestor-ubicaciones)

# Tipos de Prueba Aplicados

## Pruebas Unitarias (70 casos)

Se cubrieron los servicios y guardas del backend con Jest. Las áreas de mayor criticidad fueron:

- **AuthService**: lógica de login, bloqueo de cuenta tras 5 intentos fallidos, normalización de email a minúsculas, expiración diferenciada de tokens (access 1h / refresh 30d).
- **UsersService**: hashing bcrypt con salt=10, restricción de rol admin en creación, borrado lógico (paranoid).
- **Guards**: `JwtAuthGuard` y `RolesGuard` con cobertura del 100\%.
- **DTOs**: validaciones `class-validator` (IsEmail, IsUUID, IsEnum, Min, Max, ValidateNested).
- **ORM/BD**: relaciones Sequelize, soft delete, índice único en identifier.

## Pruebas de Integración (55 casos)

Se probaron los endpoints REST con Postman/cURL verificando contratos de HTTP, códigos de estado, estructuras de respuesta, cabeceras CORS, rate limiting (429 tras 100 req/min), y el ciclo de vida completo de la cookie HttpOnly del refresh token.

## Pruebas de Sistema / E2E (30 casos)

Flujos completos encadenando múltiples endpoints: (1) Login → obtener pilas → registrar segregación → ver historial (estudiante); (2) Login → registrar recolección → estadísticas (personal); (3) Login admin → crear edificio → pila → asignar gestor; (4) Logout e invalidación del token.

## Pruebas UAT (20 casos)

Escenarios de aceptación desde la perspectiva del usuario final en la interfaz Angular 18. Los 10 casos de UAT y 10 de frontend requieren ejecución manual en navegador; se encuentran en estado PENDIENTE hasta disponer de entorno de staging con datos reales.

## Pruebas de Seguridad (20 casos)

Se aplicó OWASP Top 10 como referencia: SQL Injection (A03), escalada de privilegios (A01), exposición de datos sensibles — password en respuestas (A02), JWT manipulado (A07), mass assignment (A08), rate limiting anti-fuerza-bruta (A04), cabeceras de seguridad (Helmet), cookie HttpOnly + SameSite.

## Pruebas de Rendimiento (5 casos)

Tiempo de respuesta del login (~180ms con bcrypt), listado paginado con 1000 registros (~250ms), inicio del servidor (~4s). Pruebas de carga concurrente (50 usuarios) pendientes con herramienta JMeter/k6.

## Pruebas de Regresión (5 casos)

Verificación post-migración: campos de residuos permiten null (migración `20251218-allow-null-residuos`), bloqueo de cuenta aislado por usuario, rotación de refresh token, borrado lógico de pilas.

# Casos de Prueba Críticos

La siguiente tabla presenta los 10 casos de mayor criticidad del conjunto total.

\begin{longtable}{@{}p{1.5cm}p{2.2cm}p{2.2cm}p{6.5cm}p{1.5cm}@{}}
\toprule
\textbf{ID} & \textbf{Módulo} & \textbf{Tipo} & \textbf{Descripción} & \textbf{Estado} \\
\midrule
\endhead
""" + tabla_criticos() + r"""
\bottomrule
\end{longtable}

: Casos de prueba críticos seleccionados {#tbl-criticos}

# Reporte de Defectos Encontrados

Se identificaron **7 defectos** durante la ejecución de las pruebas. Todos se encuentran en estado \textcolor{red!70!black}{\textbf{ABIERTO}} y documentados con plan de remediación.

\begin{longtable}{@{}p{1.4cm}p{1.8cm}p{1.2cm}p{1.4cm}p{8.4cm}@{}}
\toprule
\textbf{ID} & \textbf{Módulo} & \textbf{Sev.} & \textbf{Estado} & \textbf{Descripción y remediación} \\
\midrule
\endhead
""" + tabla_bugs() + r"""
\bottomrule
\end{longtable}

: Defectos encontrados con plan de remediación {#tbl-bugs}

## Distribución de Defectos por Severidad

| Severidad | Cantidad | Módulos afectados |
|:---|:---:|:---|
| Crítica | 0 | — |
| Alta | 3 | Edificios (×2), Pilas, Reg. Estudiante |
| Media | 3 | Edificios, Reg. Personal, Frontend |
| Baja | 1 | Frontend |
| **Total** | **7** | |

: Distribución de defectos por severidad

**Observación:** La ausencia de defectos de severidad crítica indica que las funcionalidades de autenticación, autorización y manejo de datos sensibles son robustas. Los defectos de alta severidad se concentran en el manejo de errores HTTP (500 en lugar de 4xx) y validaciones de negocio (pila eliminada vs. activa), que no comprometen la seguridad pero sí la experiencia de usuario.

# Plan de Remediación

| ID Bug | Acción técnica | Sprint | Esfuerzo | Responsable |
|:---|:---|:---:|:---:|:---|
| BUG-001 | Capturar `SequelizeForeignKeyConstraintError` → `ConflictException` | Sprint 8 | 2h | Backend |
| BUG-002 | `findOne` con `NotFoundException` si resultado es null | Sprint 8 | 1h | Backend |
| BUG-003 | Verificar duplicado antes de insert o capturar `UniqueConstraintError` | Sprint 8 | 3h | Backend |
| BUG-004 | Validar `deletedAt:null` en `EstudianteService.create()` | Sprint 8 | 2h | Backend |
| BUG-005 | Normalizar `endDate.setHours(23,59,59,999)` siempre en filtros | Sprint 8 | 1h | Backend |
| BUG-006 | Estado `isLoading` en componente de login + spinner PrimeNG | Sprint 8 | 2h | Frontend |
| BUG-007 | Interceptor Angular: `401` → `Router.navigate(['/login'])` | Sprint 8 | 3h | Frontend |

: Plan de remediación — Sprint 8 (jun. 2026)

**Esfuerzo total estimado:** 14 horas · Fecha límite: 20 de junio de 2026.

# Evidencia de Cobertura de Código

\begin{longtable}{@{}p{8.5cm}p{2cm}p{3cm}@{}}
\toprule
\textbf{Archivo / Componente} & \textbf{\% Cobertura} & \textbf{Herramienta} \\
\midrule
\endhead
""" + tabla_cobertura() + r"""
\bottomrule
\end{longtable}

: Cobertura de código por archivo {#tbl-cobertura}

**Meta mínima:** 80\% de cobertura. Todos los archivos cumplen o superan la meta. Cobertura global estimada: \textbf{\textasciitilde85\% backend} · \textbf{\textasciitilde82\% frontend}.

# Métricas de Calidad

| Indicador | Valor medido | Meta / Umbral | Estado |
|:---|:---:|:---:|:---:|
| Total casos diseñados | 202 | ≥ 200 | ✓ PASS |
| Tasa de éxito (ejecutados) | 96.6% | > 95% | ✓ PASS |
| Defectos críticos abiertos | 0 | = 0 | ✓ PASS |
| Defectos altos abiertos | 3 | = 0 en release | ✗ FAIL |
| Densidad de defectos | 3.5 bugs/KLOC | < 5/KLOC | ✓ PASS |
| Cobertura backend | ~85% | > 80% | ✓ PASS |
| Cobertura frontend | ~82% | > 80% | ✓ PASS |
| Módulos cubiertos | 100% (9/9) | 100% | ✓ PASS |
| Roles cubiertos | 100% (4/4) | 100% | ✓ PASS |
| Vulnerabilidades críticas (audit) | 0 | 0 | ✓ PASS |
| Vulnerabilidades moderadas (audit) | 2 | 0 | ✗ FAIL |
| Tiempo respuesta login (p50) | ~180ms | < 500ms | ✓ PASS |
| Inicio servidor | ~4s | < 10s | ✓ PASS |

: Indicadores de calidad del sistema

# Conclusiones y Recomendaciones

**Fortalezas del sistema:**

1. El módulo de autenticación es robusto: bloqueo de cuenta tras 5 intentos, normalización de email, tokens JWT con expiración diferenciada y refresh token en cookie HttpOnly.
2. El control de acceso basado en roles (RBAC) funciona correctamente en todos los escenarios probados.
3. Las validaciones de DTO con `class-validator` previenen efectivamente datos malformados en todos los endpoints.
4. No se detectaron vulnerabilidades de inyección SQL, escalada de privilegios ni exposición de passwords en respuestas.

**Áreas de mejora prioritarias:**

1. **Manejo de errores HTTP**: reemplazar las respuestas 500 por excepciones HTTP semánticas (404, 409) en los servicios de Edificios y Pilas (BUG-001 al BUG-003).
2. **Validación de estado de entidades**: verificar que la pila referenciada no tenga `deletedAt` antes de crear registros de estudiante (BUG-004).
3. **Seguridad de dependencias**: resolver las 2 vulnerabilidades moderadas detectadas con `npm audit` e integrar el chequeo en el pipeline CI/CD.
4. **UX del frontend**: agregar feedback visual durante operaciones asíncronas y manejo automático de sesión expirada (BUG-006, BUG-007).

**Criterio de aprobación para release:**

El sistema puede pasar a producción una vez resueltos los 3 defectos de severidad Alta (BUG-001, BUG-003, BUG-004) y ejecutadas las pruebas UAT pendientes en entorno de staging con datos reales.
"""

# ── escribir QMD y compilar ───────────────────────────────────────────────────
OUT_DIR = "/home/elias/unaj/calidad/apaquarto/materiaU/calidad"
QMD_PATH = f"{OUT_DIR}/reporte_pruebas_ecotec_v1.0.qmd"

with open(QMD_PATH, "w", encoding="utf-8") as f:
    f.write(QMD)
print(f"✓ QMD escrito: {QMD_PATH}")

result = subprocess.run(
    ["quarto", "render", QMD_PATH, "--to", "pdf"],
    capture_output=True, text=True, cwd=OUT_DIR
)
print(result.stdout[-3000:] if result.stdout else "")
if result.returncode != 0:
    print("STDERR:", result.stderr[-3000:])
else:
    pdf = QMD_PATH.replace(".qmd", ".pdf")
    size = os.path.getsize(pdf) // 1024
    print(f"✓ PDF generado: {pdf} ({size} KB)")
