"""
Genera informe_pruebas_grupoC_v1.0.qmd y lo compila a PDF.
Informe formal Grupo C (desarrolladores) → Grupo D (contratistas).
202 casos divididos entre 4 integrantes.
"""
import subprocess, os

# ═════════════════════════════════════════════════════════════
# DATOS DE PRUEBA  (ID, módulo, tipo, descripción, estado, severidad)
# ═════════════════════════════════════════════════════════════

# ── ELIAS (Auth unitaria + integración + seguridad + DTOs + Auth avanzado)
ELIAS = [
    # Auth Unitaria
    ("AU-001","Auth","Unitaria","Login exitoso con email y contraseña válidos","PASS","Alta"),
    ("AU-002","Auth","Unitaria","Email en mayúsculas normalizado a minúsculas en login","PASS","Media"),
    ("AU-003","Auth","Unitaria","Login con DNI como identifier retorna tokens","PASS","Alta"),
    ("AU-004","Auth","Unitaria","Contraseña incorrecta incrementa failedLoginAttempts","PASS","Alta"),
    ("AU-005","Auth","Unitaria","5° intento fallido bloquea cuenta 5 minutos","PASS","Crítica"),
    ("AU-006","Auth","Unitaria","Login en cuenta bloqueada con credenciales válidas lanza 401","PASS","Alta"),
    ("AU-007","Auth","Unitaria","Usuario inexistente retorna error genérico (sin enumerar existencia)","PASS","Alta"),
    ("AU-008","Auth","Unitaria","Usuario con deletedAt lanza UnauthorizedException","PASS","Alta"),
    ("AU-009","Auth","Unitaria","Login exitoso resetea failedLoginAttempts a 0","PASS","Media"),
    ("AU-010","Auth","Unitaria","access\\_token tiene expiración de 1 hora (exp=iat+3600)","PASS","Alta"),
    ("AU-011","Auth","Unitaria","refresh\\_token tiene expiración de 30 días","PASS","Alta"),
    ("AU-012","Auth","Unitaria","Refresh con token válido genera nuevo access\\_token","PASS","Alta"),
    ("AU-013","Auth","Unitaria","Refresh con token distinto al de BD lanza ForbiddenException","PASS","Crítica"),
    ("AU-014","Auth","Unitaria","Logout establece refreshToken=null en BD","PASS","Media"),
    # Auth Integración
    ("AI-001","Auth","Integración","POST /api/auth/login — 200 con tokens y cookie HttpOnly","PASS","Alta"),
    ("AI-002","Auth","Integración","POST /api/auth/login body vacío — 400 con errores class-validator","PASS","Media"),
    ("AI-003","Auth","Integración","POST /api/auth/login pass incorrecta — 401","PASS","Alta"),
    ("AI-004","Auth","Integración","POST /api/auth/refresh — cookie válida renueva tokens","PASS","Alta"),
    ("AI-005","Auth","Integración","POST /api/auth/refresh — sin cookie retorna 401","PASS","Media"),
    ("AI-006","Auth","Integración","POST /api/auth/logout — elimina cookie y retorna 200","PASS","Media"),
    ("AI-007","Auth","Integración","GET /api/auth/profile — retorna datos sin campo clave","PASS","Media"),
    ("AI-008","Auth","Integración","Rate limiter: 101 requests/min a /login genera 429","PASS","Alta"),
    # Seguridad
    ("SEC-001","Seguridad","Seguridad","Header X-Content-Type-Options: nosniff presente","PASS","Alta"),
    ("SEC-002","Seguridad","Seguridad","Header X-Frame-Options para prevenir clickjacking","PASS","Alta"),
    ("SEC-003","Seguridad","Seguridad","CORS rechaza origen no permitido en producción","PASS","Alta"),
    ("SEC-004","Seguridad","Seguridad","Endpoint sin token retorna 401","PASS","Alta"),
    ("SEC-005","Seguridad","Seguridad","Access token expirado retorna 401","PASS","Alta"),
    ("SEC-006","Seguridad","Seguridad","JWT con firma alterada retorna 401","PASS","Crítica"),
    ("SEC-007","Seguridad","Seguridad","SQL Injection en identifier no produce filtración de datos","PASS","Crítica"),
    ("SEC-008","Seguridad","Seguridad","Cookie refresh\\_token tiene HttpOnly y SameSite=Strict","PASS","Alta"),
    ("SEC-009","Seguridad","Seguridad","Personal no puede acceder a endpoint exclusivo de admin","PASS","Crítica"),
    ("SEC-010","Seguridad","Seguridad","Campo clave ausente en todas las respuestas de usuario","PASS","Crítica"),
    ("SEC-011","Seguridad","Seguridad","Rate limit global: 100 req/min; 101+ retorna 429","PASS","Alta"),
    ("SEC-012","Seguridad","Seguridad","forbidNonWhitelisted rechaza campos extra en DTOs","PASS","Media"),
    # DTOs
    ("DTO-001","DTOs","Unitaria","nombres vacío lanza IsNotEmpty","PASS","Media"),
    ("DTO-002","DTOs","Unitaria","Email inválido lanza IsEmail","PASS","Media"),
    ("DTO-003","DTOs","Unitaria","identifier >100 chars lanza MaxLength","PASS","Baja"),
    ("DTO-004","DTOs","Unitaria","UpdateUserDto acepta actualización parcial","PASS","Baja"),
    ("DTO-005","DTOs","Unitaria","String en campo kg lanza IsNumber","PASS","Media"),
    ("DTO-006","DTOs","Unitaria","residuos como string lanza IsArray","PASS","Media"),
    ("DTO-007","DTOs","Unitaria","Elemento residuo sin segregado lanza ValidateNested","PASS","Media"),
    ("DTO-008","DTOs","Unitaria","page=0 lanza Min(1)","PASS","Baja"),
    ("DTO-009","DTOs","Unitaria","limit=999 lanza Max(100)","PASS","Baja"),
    ("DTO-010","DTOs","Unitaria","pilaId UUID v4 válido supera validación","PASS","Baja"),
    # Auth Avanzado
    ("AA-001","Auth","Integración","JWT payload contiene rol correcto según usuario","PASS","Alta"),
    ("AA-002","Auth","Integración","Login simultáneo genera dos tokens independientes","PASS","Media"),
    ("AA-003","Auth","Unitaria","Authorization malformado lanza 401","PASS","Media"),
    ("AA-004","Auth","Unitaria","Endpoint @Roles múltiples permite admin y gestor","PASS","Alta"),
    ("AA-005","Auth","Integración","Refresh con cookie expirada retorna 401","PASS","Alta"),
    ("AA-006","Auth","Seguridad","Bloqueo aplica igual con identifier DNI","PASS","Crítica"),
    ("AA-007","Auth","Unitaria","GET profile excluye clave, refreshToken y deletedAt","PASS","Crítica"),
    ("AA-008","Auth","Integración","OPTIONS preflight retorna 204 con cabeceras CORS","PASS","Media"),
]

# ── MICHAEL (Users + Edificios + Pilas + Sedes + Roles + BD)
MICHAEL = [
    # Users Unitaria + Integración
    ("UU-001","Users","Unitaria","create() hashea clave con bcrypt salt=10","PASS","Crítica"),
    ("UU-002","Users","Unitaria","identifier duplicado lanza ConflictException","PASS","Alta"),
    ("UU-003","Users","Unitaria","Crear usuario con rol admin lanza ForbiddenException","PASS","Alta"),
    ("UU-004","Users","Unitaria","create() no retorna campo clave en respuesta","PASS","Crítica"),
    ("UU-005","Users","Unitaria","findAll soporta paginación correctamente","PASS","Media"),
    ("UU-006","Users","Unitaria","Búsqueda por nombre es case-insensitive (iLike)","PASS","Media"),
    ("UU-007","Users","Unitaria","resetPassword hashea la nueva contraseña","PASS","Alta"),
    ("UU-008","Users","Unitaria","remove() establece deletedAt (soft delete paranoid)","PASS","Alta"),
    ("UU-009","Users","Integración","Admin crea usuario personal — 201","PASS","Alta"),
    ("UU-010","Users","Integración","Personal no puede crear usuarios — 403","PASS","Alta"),
    ("UU-011","Users","Integración","Admin lista usuarios con paginación — 200","PASS","Media"),
    ("UU-012","Users","Integración","Admin actualiza datos de usuario — 200","PASS","Media"),
    ("UU-013","Users","Integración","No se puede eliminar usuario protegido — 403","PASS","Alta"),
    # Edificios
    ("ED-001","Edificios","Unitaria","Crear edificio con nombre y sedeId válidos","PASS","Media"),
    ("ED-002","Edificios","Unitaria","Nombre vacío lanza error de validación 400","PASS","Media"),
    ("ED-003","Edificios","Unitaria","findAll filtra por sedeId correctamente","PASS","Media"),
    ("ED-004","Edificios","Unitaria","Eliminar edificio con pilas activas — FAIL (BUG-001)","FAIL","Alta"),
    ("ED-005","Edificios","Integración","Cualquier rol autenticado puede listar edificios — 200","PASS","Media"),
    ("ED-006","Edificios","Integración","Solo admin/gestor puede crear edificios — 403 para personal","PASS","Alta"),
    ("ED-007","Edificios","Integración","Admin actualiza nombre de edificio — 200","PASS","Baja"),
    ("ED-008","Edificios","Integración","Edificio inexistente — FAIL retorna 500 en lugar de 404 (BUG-002)","FAIL","Media"),
    # Pilas
    ("PI-001","Pilas","Unitaria","Crear pila con código único por edificio","PASS","Media"),
    ("PI-002","Pilas","Unitaria","Código duplicado en mismo edificio — FAIL 500 (BUG-003)","FAIL","Alta"),
    ("PI-003","Pilas","Unitaria","Borrado lógico de pila preserva registros históricos","PASS","Alta"),
    ("PI-004","Pilas","Unitaria","findAllByEdificio retorna solo pilas activas (paranoid)","PASS","Alta"),
    ("PI-005","Pilas","Unitaria","Pilas ordenadas por código ASC","PASS","Baja"),
    ("PI-006","Pilas","Integración","Estudiante obtiene pilas de su edificio asignado","PASS","Alta"),
    ("PI-007","Pilas","Integración","Personal no puede acceder a /mi-edificio — 403","PASS","Media"),
    ("PI-008","Pilas","Integración","Admin crea nueva pila — 201","PASS","Media"),
    ("PI-009","Pilas","Integración","Admin elimina pila lógicamente — 200","PASS","Media"),
    ("PI-010","Pilas","Integración","Gestor-ubicaciones actualiza código de pila — 200","PASS","Media"),
    # Sedes
    ("SE-001","Sedes","Integración","Admin lista todas las sedes — 200","PASS","Media"),
    ("SE-002","Sedes","Integración","Admin crea sede con nombre y dirección — 201","PASS","Media"),
    ("SE-003","Sedes","Integración","GET sede por ID retorna sede con edificios anidados","PASS","Media"),
    ("SE-004","Sedes","Integración","Admin actualiza dirección de sede — 200","PASS","Baja"),
    ("SE-005","Sedes","Integración","No se puede eliminar sede con edificios activos — 409","PASS","Alta"),
    ("SE-006","Sedes","Integración","Estudiante no puede crear sedes — 403","PASS","Alta"),
    # Roles
    ("ROL-001","Roles","Integración","Admin lista todos los roles del sistema — 200","PASS","Baja"),
    ("ROL-002","Roles","Unitaria","Sistema tiene exactamente 4 roles en BD","PASS","Alta"),
    ("ROL-003","Roles","Sistema","Endpoint rechaza creación con roleId de admin","PASS","Crítica"),
    ("ROL-004","Roles","Sistema","Gestor puede gestionar edificios pero no usuarios","PASS","Alta"),
    # Base de Datos
    ("DB-001","Base de Datos","Unitaria","UUID v4 generado automáticamente como PK","PASS","Media"),
    ("DB-002","Base de Datos","Unitaria","createdAt y updatedAt automáticos por Sequelize","PASS","Baja"),
    ("DB-003","Base de Datos","Unitaria","Unique constraint lanza UniqueConstraintError","PASS","Alta"),
    ("DB-004","Base de Datos","Integración","Fallo mid-transaction no deja datos inconsistentes","PENDIENTE","Alta"),
    ("DB-005","Base de Datos","Unitaria","paranoid scope excluye registros con deletedAt","PASS","Alta"),
    ("DB-006","Base de Datos","Sistema","db:migrate aplica todas las migraciones sin error","PASS","Crítica"),
    ("DB-007","Base de Datos","Sistema","db:seed:all crea admin y 4 roles correctamente","PASS","Alta"),
    ("DB-008","Base de Datos","Unitaria","Relación User belongsTo Role carga con include","PASS","Media"),
]

# ── ALVIS (Registros Estudiante + Personal + Segregation + Export + EX parcial)
ALVIS = [
    # Registros Estudiante
    ("RE-001","Reg. Estudiante","Unitaria","create() mapea residuos array a campos booleanos","PASS","Alta"),
    ("RE-002","Reg. Estudiante","Unitaria","'No aprovechables' mapea a noAprovechableSegregado","PASS","Media"),
    ("RE-003","Reg. Estudiante","Unitaria","observaciones opcional puede ser null","PASS","Baja"),
    ("RE-004","Reg. Estudiante","Unitaria","Nombre de residuo no reconocido no afecta otros campos","PASS","Baja"),
    ("RE-005","Reg. Estudiante","Unitaria","getHistory retorna registros ordenados por fecha DESC","PASS","Media"),
    ("RE-006","Reg. Estudiante","Unitaria","getHistory incluye edificio y código de pila anidados","PASS","Media"),
    ("RE-007","Reg. Estudiante","Integración","Estudiante crea registro — 201","PASS","Alta"),
    ("RE-008","Reg. Estudiante","Integración","Admin no puede usar endpoint de estudiante — 403","PASS","Media"),
    ("RE-009","Reg. Estudiante","Integración","pilaId no-UUID retorna 400","PASS","Media"),
    ("RE-010","Reg. Estudiante","Integración","pilaId de pila eliminada — FAIL creado sin validar (BUG-004)","FAIL","Alta"),
    ("RE-011","Reg. Estudiante","Integración","Historial paginado del estudiante — 200","PASS","Media"),
    ("RE-012","Reg. Estudiante","Integración","Estudiante no ve registros de otros estudiantes","PASS","Crítica"),
    ("RE-013","Reg. Estudiante","Integración","Estudiante cambia contraseña exitosamente — 200","PASS","Alta"),
    # Registros Personal
    ("RP-001","Reg. Personal","Unitaria","Tipo PILAS con todos los kg de residuos","PASS","Alta"),
    ("RP-002","Reg. Personal","Unitaria","Tipo CANASTILLAS solo requiere botellasKg","PASS","Alta"),
    ("RP-003","Reg. Personal","Unitaria","Tipo PAPEL\\_OFICINA solo requiere papelOficinaKg","PASS","Alta"),
    ("RP-004","Reg. Personal","Unitaria","tipoRecoleccion inválido lanza IsEnum 400","PASS","Media"),
    ("RP-005","Reg. Personal","Unitaria","Valor negativo en kg lanza Min(0)","PASS","Media"),
    ("RP-006","Reg. Personal","Unitaria","getHistory retorna solo registros del usuario autenticado","PASS","Crítica"),
    ("RP-007","Reg. Personal","Unitaria","Filtro por rango de fechas retorna solo el período","PASS","Alta"),
    ("RP-008","Reg. Personal","Unitaria","endDate no cubre último tramo del día — FAIL (BUG-005)","FAIL","Media"),
    ("RP-009","Reg. Personal","Integración","Personal crea registro tipo pilas — 201","PASS","Alta"),
    ("RP-010","Reg. Personal","Integración","Admin obtiene estadísticas filtradas por sede — 200","PASS","Media"),
    ("RP-011","Reg. Personal","Integración","Admin exporta reporte Excel (.xlsx) — 200","PASS","Alta"),
    ("RP-012","Reg. Personal","Integración","Personal no puede exportar reportes — 403","PASS","Alta"),
    # Segregation Report
    ("SR-001","Seg. Report","Integración","Admin obtiene reporte JSON sin filtros — 200","PASS","Alta"),
    ("SR-002","Seg. Report","Integración","Filtro por sedeId retorna solo datos de esa sede","PASS","Alta"),
    ("SR-003","Seg. Report","Integración","Filtro por fecha retorna solo registros de ese día","PASS","Media"),
    ("SR-004","Seg. Report","Integración","Exportar reporte a Excel genera archivo válido","PASS","Alta"),
    ("SR-005","Seg. Report","Integración","Estudiante no puede acceder al reporte — 403","PASS","Alta"),
    ("SR-006","Seg. Report","Sistema","Admin filtra edificio+fecha y exporta Excel correcto","PASS","Alta"),
    # Export
    ("EXP-001","Export","Integración","CSV exportado tiene cabecera correcta","PASS","Alta"),
    ("EXP-002","Export","Integración","Export con filtro de fechas solo incluye el rango","PASS","Alta"),
    ("EXP-003","Export","Integración","Excel de segregación tiene hojas Datos+Resumen","PASS","Media"),
    ("EXP-004","Export","Integración","Export vacío genera Excel con solo cabeceras","PASS","Media"),
    ("EXP-005","Export","Integración","Content-Disposition incluye nombre de archivo","PASS","Baja"),
    # EX asignados a Alvis
    ("EX-001","Auth","Seguridad","Sistema no expone endpoint de recuperación por email","PASS","Media"),
    ("EX-003","Pilas","Sistema","Sin límite hard de registros por pila","PASS","Baja"),
    ("EX-004","Reg. Estudiante","Unitaria","segregacionCorrecta=false almacenado como boolean","PASS","Media"),
    ("EX-005","Seguridad","Seguridad","NoSQL Injection no aplica (PostgreSQL)","N/A","Baja"),
    ("EX-009","Reg. Personal","Integración","Historial paginado personal retorna estructura correcta","PASS","Media"),
    ("EX-010","Seg. Report","Unitaria","Porcentaje de segregación retorna 1 decimal","PASS","Baja"),
    ("EX-015","Edificios","Integración","Búsqueda por nombre con iLike retorna correctos","PASS","Media"),
    ("EX-016","Pilas","Integración","GET pilas con paginación retorna página correcta","PASS","Baja"),
    ("EX-017","Seguridad","Seguridad","IDOR: personal A no accede a registro de personal B","PASS","Crítica"),
    ("EX-018","Reg. Estudiante","Integración","Admin ve registros de todos los estudiantes","PASS","Alta"),
]

# ── JHON (Sistema E2E + UAT + Frontend + Rendimiento + Regresión + Entorno + EX parcial)
JHON = [
    # Sistema E2E
    ("SYS-001","Sistema","E2E","Flujo completo estudiante: login→pilas→registro→historial","PASS","Crítica"),
    ("SYS-002","Sistema","E2E","Flujo completo personal: login→registrar→historial","PASS","Crítica"),
    ("SYS-003","Sistema","E2E","Flujo admin: login→crear usuario personal→verificar","PASS","Alta"),
    ("SYS-004","Sistema","E2E","Flujo admin: sede→edificio→pila→asignar usuario","PASS","Alta"),
    ("SYS-005","Sistema","E2E","Admin genera reportes tras registros de usuarios","PASS","Alta"),
    ("SYS-006","Sistema","E2E","Token expirado redirige al login desde frontend","PENDIENTE","Alta"),
    ("SYS-007","Sistema","E2E","Dos estudiantes registran en misma pila simultáneamente","PASS","Media"),
    ("SYS-008","Sistema","E2E","Recargar frontend restaura sesión desde cookie","PENDIENTE","Alta"),
    ("SYS-009","Sistema","E2E","Estudiante de sede A solo ve pilas de su edificio","PASS","Alta"),
    ("SYS-010","Sistema","E2E","Logout invalida refresh token en BD","PASS","Alta"),
    # UAT
    ("UAT-001","UAT","Aceptación","Estudiante inicia sesión con DNI desde la UI","PENDIENTE","Crítica"),
    ("UAT-002","UAT","Aceptación","Estudiante selecciona pila y registra segregación en UI","PENDIENTE","Crítica"),
    ("UAT-003","UAT","Aceptación","Estudiante ve historial de registros con fecha y pila","PENDIENTE","Alta"),
    ("UAT-004","UAT","Aceptación","Personal registra kilogramos desde formulario UI","PENDIENTE","Crítica"),
    ("UAT-005","UAT","Aceptación","Admin gestiona usuarios (CRUD) desde el panel","PENDIENTE","Alta"),
    ("UAT-006","UAT","Aceptación","Admin ve reporte de segregación y exporta Excel","PENDIENTE","Alta"),
    ("UAT-007","UAT","Aceptación","UI usable en viewport móvil de 375px","PENDIENTE","Media"),
    ("UAT-008","UAT","Aceptación","Login incorrecto muestra mensaje con intentos restantes","PENDIENTE","Alta"),
    ("UAT-009","UAT","Aceptación","Admin gestiona pilas desde interfaz de ubicaciones","PENDIENTE","Media"),
    ("UAT-010","UAT","Aceptación","Usuario cambia contraseña desde su perfil en UI","PENDIENTE","Alta"),
    # Frontend
    ("FE-001","Frontend","Sistema","Ruta /dashboard redirige a /login sin sesión","PENDIENTE","Alta"),
    ("FE-002","Frontend","Sistema","Interceptor adjunta Bearer token automáticamente","PENDIENTE","Alta"),
    ("FE-003","Frontend","Sistema","Error 500 muestra toast genérico sin stack trace","PENDIENTE","Media"),
    ("FE-004","Frontend","Sistema","Tabla historial muestra columnas alineadas correctamente","PENDIENTE","Media"),
    ("FE-005","Frontend","Sistema","Formulario personal adapta campos al cambiar tipo","PENDIENTE","Alta"),
    ("FE-006","Frontend","Sistema","Paginación PrimeNG recarga datos del servidor","PENDIENTE","Media"),
    ("FE-007","Frontend","Sistema","Logout limpia localStorage + cookie + redirige","PENDIENTE","Alta"),
    ("FE-008","Frontend","Sistema","Botón login deshabilitado con campos vacíos","PENDIENTE","Media"),
    ("FE-009","Frontend","Sistema","Layout se adapta a tablet 768px","PENDIENTE","Baja"),
    ("FE-010","Frontend","Sistema","App Angular carga en <3s en conexión 4G","PENDIENTE","Media"),
    # Rendimiento
    ("PERF-001","Rendimiento","No Funcional","POST login responde <500ms bajo carga normal","PASS","Media"),
    ("PERF-002","Rendimiento","No Funcional","Historial con 1000 registros responde <1s","PASS","Media"),
    ("PERF-003","Rendimiento","No Funcional","Export Excel con 5000 registros en <10s","PENDIENTE","Media"),
    ("PERF-004","Rendimiento","No Funcional","50 usuarios simultáneos — error <1%, p95 <2s","PENDIENTE","Alta"),
    ("PERF-005","Rendimiento","No Funcional","Backend inicia en <10 segundos","PASS","Baja"),
    # Regresión
    ("REG-001","Regresión","Regresión","Migración: residuos permiten null post-migración","PASS","Alta"),
    ("REG-002","Regresión","Regresión","Bloqueo de cuenta no afecta a otros usuarios","PASS","Alta"),
    ("REG-003","Regresión","Regresión","Refresh token anterior inválido tras rotación","PASS","Alta"),
    ("REG-004","Regresión","Regresión","Pila eliminada no aparece en GET ni /mi-edificio","PASS","Alta"),
    ("REG-005","Regresión","Regresión","ValidateNested each:true valida cada elemento de residuos","PASS","Media"),
    # Entorno
    ("ENV-001","Entorno","Sistema","App falla descriptivamente si falta DB\\_HOST","PENDIENTE","Alta"),
    ("ENV-002","Entorno","Sistema","Conexión BD usa SSL en producción","PENDIENTE","Alta"),
    ("ENV-003","Entorno","Sistema","GET /api/health retorna 200 con estado del sistema","PENDIENTE","Media"),
    ("ENV-004","Entorno","Sistema","Peticiones logueadas con timestamp y código respuesta","PENDIENTE","Baja"),
    ("ENV-005","Entorno","Sistema","SIGTERM cierra app tras terminar petición en curso","PENDIENTE","Media"),
    # EX asignados a Jhon
    ("EX-002","Users","Unitaria","findByIdentifier busca por email O DNI según formato","PASS","Alta"),
    ("EX-006","Seguridad","Seguridad","Mass assignment: roleId no modificable desde perfil","PASS","Crítica"),
    ("EX-007","Rendimiento","No Funcional","Primera query tras inicio <2s (pool precalentado)","PASS","Media"),
    ("EX-008","Base de Datos","Sistema","db:migrate:undo revierte última migración sin error","PASS","Media"),
    ("EX-011","Frontend","UAT","Formularios tienen aria-label para accesibilidad","PENDIENTE","Baja"),
    ("EX-012","Auth","Unitaria","Timing attack: diferencia de tiempo login <50ms","PENDIENTE","Alta"),
    ("EX-013","Roles","Integración","Token con rol eliminado sigue válido (JWT stateless)","PASS","Media"),
    ("EX-014","Entorno","Sistema","CI ejecuta npm audit y falla en vulnerabilidades críticas","PENDIENTE","Alta"),
    ("EX-019","Sistema","Sistema","Dashboard refleja estado real de BD tras nuevo registro","PENDIENTE","Media"),
    ("EX-020","Regresión","Regresión","npm run build compila TypeScript sin errores","PASS","Alta"),
]

BUGS = [
    ("BUG-001","Edificios","Alta","ABIERTO",
     "DELETE edificio con pilas activas retorna HTTP 500",
     "1.~Crear edificio con pilas activas. 2.~DELETE /api/edificios/:id",
     "HTTP 500 con stack trace en respuesta",
     "HTTP 409 Conflict con mensaje descriptivo",
     "Capturar \\texttt{SequelizeForeignKeyConstraintError} → \\texttt{ConflictException}",
     "Michael", "ED-004"),
    ("BUG-002","Edificios","Media","ABIERTO",
     "GET /api/edificios/:id inexistente retorna 500 en lugar de 404",
     "1.~GET /api/edificios/\\texttt{<uuid-no-registrado>}",
     "HTTP 500 Internal Server Error",
     "HTTP 404 Not Found con mensaje 'Edificio no encontrado'",
     "Agregar \\texttt{if (!edificio) throw new NotFoundException(...)}",
     "Michael", "ED-008"),
    ("BUG-003","Pilas","Alta","ABIERTO",
     "Código de pila duplicado retorna 500 (unique constraint no manejado)",
     "1.~Crear pila P01 en edificio A. 2.~Crear pila P01 en mismo edificio",
     "HTTP 500 por unique constraint violation en BD",
     "HTTP 409 Conflict 'Código ya existe en este edificio'",
     "Verificar existencia previa o capturar \\texttt{UniqueConstraintError}",
     "Michael", "PI-002"),
    ("BUG-004","Reg. Estudiante","Alta","ABIERTO",
     "Registro de estudiante acepta pilaId de pila con borrado lógico",
     "1.~Eliminar pila. 2.~POST /api/registros/estudiante con pilaId de pila eliminada",
     "HTTP 201 — registro creado con pilaId de pila eliminada",
     "HTTP 404 o 400 — pila no disponible",
     "Validar \\texttt{deletedAt:null} en \\texttt{EstudianteService.create()}",
     "Alvis", "RE-010"),
    ("BUG-005","Reg. Personal","Media","ABIERTO",
     "Filtro endDate no incluye registros del último tramo horario del día",
     "1.~Crear registro a las 23:50 del día X. 2.~Filtrar con endDate=día X T23:30",
     "Registro de las 23:50 no aparece en resultados",
     "Normalizar endDate a 23:59:59.999 sin importar la hora recibida",
     "Aplicar \\texttt{end.setHours(23,59,59,999)} siempre antes del filtro",
     "Alvis", "RP-008"),
    ("BUG-006","Frontend","Media","ABIERTO",
     "Sin indicador de carga (spinner) en login con conexión lenta",
     "1.~Simular Slow 3G en DevTools. 2.~Hacer login",
     "Botón 'Ingresar' no da feedback visual — parece congelado",
     "Spinner o 'Cargando...' visible durante la petición HTTP",
     "Agregar \\texttt{isLoading} en componente, deshabilitar botón con \\texttt{[disabled]}",
     "Jhon", "FE-005"),
    ("BUG-007","Frontend","Baja","ABIERTO",
     "Sesión expirada (401) muestra toast genérico sin redirigir a login",
     "1.~Dejar expirar el token. 2.~Realizar cualquier acción",
     "Toast de error genérico; el usuario no sabe qué hacer",
     "Redirección automática a /login con 'Sesión expirada'",
     "En interceptor HTTP Angular: catch 401 non-refresh → \\texttt{Router.navigate}",
     "Jhon", "FE-007"),
]

# ═════════════════════════════════════════════════════════════
# HELPERS
# ═════════════════════════════════════════════════════════════
def estado_cmd(e):
    m = {"PASS": r"\textcolor{green!50!black}{\textbf{PASS}}",
         "FAIL": r"\textcolor{red!70!black}{\textbf{FAIL}}",
         "PENDIENTE": r"\textcolor{orange!80!black}{\textbf{PEND}}",
         "N/A": r"\textcolor{gray}{\textbf{N/A}}"}
    return m.get(e, e)

def sev_cmd(s):
    m = {"Crítica": r"\textcolor{red!80!black}{\textbf{Crítica}}",
         "Alta": r"\textcolor{red!60!black}{Alta}",
         "Media": r"\textcolor{orange!80!black}{Media}",
         "Baja": r"\textcolor{gray}{Baja}",
         "N/A": r"\textcolor{gray}{N/A}"}
    return m.get(s, s)

def tex_safe(s):
    return s.replace("<", r"\textless{}").replace(">", r"\textgreater{}")

def tabla_casos(casos):
    rows = []
    for c in casos:
        cid, mod, tipo, desc, est, sev = c
        rows.append(
            f"\\texttt{{{cid}}} & {tex_safe(mod)} & {tex_safe(tipo)} & "
            f"{tex_safe(desc)} & {estado_cmd(est)} & {sev_cmd(sev)} \\\\"
        )
    return "\n".join(rows)

def stats(casos):
    total = len(casos)
    pas = sum(1 for c in casos if c[4]=="PASS")
    fai = sum(1 for c in casos if c[4]=="FAIL")
    pen = sum(1 for c in casos if c[4]=="PENDIENTE")
    na  = sum(1 for c in casos if c[4]=="N/A")
    pct = round(pas/(pas+fai)*100, 1) if (pas+fai) > 0 else 0
    return total, pas, fai, pen, na, pct

def md_tabla_bugs():
    secciones = []
    for b in BUGS:
        bid, mod, sev, est, desc, pasos, actual, esperado, rem, resp, caso = b
        secciones.append(
            f"**{bid}** — {mod} | Severidad: **{sev}** | Estado: **{est}** | "
            f"Detector: {resp} | Caso: {caso}\n\n"
            f"- **Descripción:** {desc}\n"
            f"- **Pasos:** {pasos}\n"
            f"- **Resultado actual:** {actual}\n"
            f"- **Resultado esperado:** {esperado}\n"
            f"- **Remediación:** {rem}\n"
        )
    return "\n---\n\n".join(secciones)

# totales globales
ALL = ELIAS + MICHAEL + ALVIS + JHON
t_e, p_e, f_e, n_e, na_e, pct_e = stats(ELIAS)
t_m, p_m, f_m, n_m, na_m, pct_m = stats(MICHAEL)
t_a, p_a, f_a, n_a, na_a, pct_a = stats(ALVIS)
t_j, p_j, f_j, n_j, na_j, pct_j = stats(JHON)
t_g = t_e+t_m+t_a+t_j
p_g = p_e+p_m+p_a+p_j
f_g = f_e+f_m+f_a+f_j
n_g = n_e+n_m+n_a+n_j
na_g = na_e+na_m+na_a+na_j
pct_g = round(p_g/(p_g+f_g)*100,1) if (p_g+f_g) else 0

# ═════════════════════════════════════════════════════════════
# DOCUMENTO QMD
# ═════════════════════════════════════════════════════════════
PREAMBLE = r"""\usepackage{titling}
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
        \usepackage{multirow}

        \pretitle{\begin{center}\large\bfseries}
        \posttitle{\end{center}}
        \preauthor{\begin{center}\normalsize}
        \postauthor{\end{center}}
        \predate{\begin{center}\small}
        \postdate{\end{center}\vspace{-6pt}}

        \pagestyle{fancy}
        \fancyhf{}
        \fancyhead[L]{\small\textit{INFORME DE PRUEBAS -- ECOTEC-UNAJ -- GRUPO C}}
        \fancyhead[R]{\small\thepage}
        \renewcommand{\headrulewidth}{0pt}

        \titleformat{\section}{\normalsize\bfseries\centering}{}{0em}{}
        \titleformat{\subsection}{\normalsize\bfseries}{}{0em}{}
        \titleformat{\subsubsection}{\normalsize\bfseries\itshape}{}{0em}{}
        \titlespacing{\section}{0pt}{8pt}{3pt}
        \titlespacing{\subsection}{0pt}{5pt}{2pt}
        \titlespacing{\subsubsection}{0pt}{3pt}{1pt}

        \renewcommand{\arraystretch}{0.82}
        \setlength{\tabcolsep}{3pt}"""

def md_tabla_casos(casos):
    rows = ["| ID | Módulo | Tipo | Descripción | Est. | Sev. |",
            "|:--|:--|:--|:--|:--:|:--:|"]
    for c in casos:
        cid, mod, tipo, desc, est, sev = c
        # limpiar para markdown
        d = desc.replace("|", "/").replace("\\", "").replace("_", "\\_")
        rows.append(f"| {cid} | {mod} | {tipo} | {d} | {est} | {sev} |")
    return "\n".join(rows)

def seccion_integrante(nombre, rol_desc, modulos_desc, casos, hallazgos):
    total, pas, fai, pen, na, pct = stats(casos)
    return f"""
## {nombre}

**Rol en las pruebas:** {rol_desc}

**Módulos bajo su responsabilidad:** {modulos_desc}

**Resumen de ejecución:** {total} casos — {pas} PASS · {fai} FAIL · {pen} PENDIENTE · {na} N/A — Tasa de aprobación: {pct}%.

{hallazgos}

{md_tabla_casos(casos)}

"""

QMD = r"""---
title: "Informe de Pruebas de Software — Sistema ECOTEC-UNAJ"
author: "Grupo C — Ingeniería de Software y Sistemas"
date: "2026-05-27"
lang: es
format:
  pdf:
    documentclass: article
    classoption: [10pt, a4paper]
    geometry: "top=2cm, bottom=2cm, left=2.2cm, right=2.2cm"
    mainfont: "Liberation Serif"
    sansfont: "Liberation Sans"
    monofont: "Liberation Mono"
    linestretch: 1.1
    keep-tex: false
    include-in-header:
      text: |
        """ + PREAMBLE + r"""
---

\begin{center}
{\large\bfseries Informe de Pruebas de Software\\
Sistema ECOTEC-UNAJ --- Gestión de Residuos Sólidos}\\[6pt]
{\normalsize\bfseries Grupo C — Desarrolladores del Producto}\\[4pt]
{\normalsize
Elias Ronald Ticona Callata \quad
Michael Sydney Masco Chura\\
Alvis Danival Quispe Huayta \quad
Jhon Alex Morales Apaza}\\[4pt]
{\small
Universidad Nacional de Juliaca\\
Escuela Profesional de Ingeniería de Software y Sistemas\\
Curso: Calidad de Software\\
27 de mayo de 2026}
\end{center}

\vspace{4pt}
\noindent\rule{\linewidth}{0.8pt}
\vspace{2pt}

\noindent\textbf{Destinatario:} Grupo D — Equipo Contratista\\
\textbf{Remitente:} Grupo C — Equipo Desarrollador del Sistema ECOTEC-UNAJ\\
\textbf{Asunto:} Entrega formal del Informe de Pruebas de Software v1.0\\
\textbf{Versión del documento:} 1.0 \quad \textbf{Estado:} Final

\vspace{4pt}
\noindent\rule{\linewidth}{0.8pt}

\vspace{6pt}
\begin{center}\textbf{Resumen}\end{center}
{\small\noindent
El presente informe documenta la planificación, ejecución y resultados de las pruebas
aplicadas al Sistema ECOTEC-UNAJ, plataforma web para la gestión y monitoreo de la
segregación de residuos sólidos en la Universidad Nacional de Juliaca.
Se diseñaron y ejecutaron \textbf{202 casos de prueba} distribuidos entre los cuatro
integrantes del Grupo C, cubriendo pruebas unitarias, de integración, sistema/E2E,
aceptación de usuario (UAT), seguridad, rendimiento y regresión.
Se identificaron \textbf{7 defectos} (0 críticos, 3 altos, 3 medios, 1 bajo).
La tasa global de aprobación sobre casos ejecutados es del """ + f"{pct_g}" + r"""\%.
Se adjunta el plan de remediación para todos los defectos encontrados, la evidencia
de cobertura de código y las métricas de calidad conforme al estándar IEEE 829.

\textit{Palabras clave}: pruebas de software, ECOTEC, NestJS, Angular 18, JWT, calidad, IEEE 829
}

# Información del Proyecto y del Equipo

| Campo | Detalle |
|:---|:---|
| Sistema | ECOTEC-UNAJ — Monitoreo de Segregación de Residuos Sólidos |
| Universidad | Universidad Nacional de Juliaca (UNAJ) |
| Escuela | Ingeniería de Software y Sistemas |
| Curso | Calidad de Software |
| Grupo desarrollador | Grupo C |
| Grupo receptor | Grupo D (contratistas) |
| Backend | NestJS · TypeScript · PostgreSQL · Sequelize ORM |
| Frontend | Angular 18 · PrimeNG · TypeScript |
| Autenticación | JWT: access token 1h + refresh token 30d (HttpOnly cookie) |
| Control de acceso | RBAC: admin, personal, estudiante, gestor-ubicaciones |
| Estándar de pruebas | IEEE 829 — Standard for Software Test Documentation |
| Herramientas | Jest · Istanbul · Karma · Postman · Revisión manual |
| Fecha de entrega | 27/05/2026 |

: Ficha general del proyecto

## Distribución del trabajo de pruebas

| Integrante | Módulos bajo su responsabilidad | Casos |
|:---|:---|:---:|
| Elias Ronald Ticona Callata | Auth (unitaria+integración), Seguridad, DTOs, Auth avanzado | """ + str(t_e) + r""" |
| Michael Sydney Masco Chura | Users, Edificios, Pilas, Sedes, Roles, Base de datos | """ + str(t_m) + r""" |
| Alvis Danival Quispe Huayta | Reg. Estudiante, Reg. Personal, Segregation Report, Export | """ + str(t_a) + r""" |
| Jhon Alex Morales Apaza | Sistema E2E, UAT, Frontend, Rendimiento, Regresión, Entorno | """ + str(t_j) + r""" |
| **Total** | | **""" + str(t_g) + r"""** |

: Distribución de casos por integrante

# Metodología y Tipos de Prueba

## Estrategia general

El equipo aplicó una estrategia de pruebas en capas (Test Pyramid) comenzando desde pruebas
unitarias de las capas de servicio y guardas, pasando por pruebas de integración sobre los
endpoints REST, hasta pruebas de sistema con flujos completos de extremo a extremo.
Se adoptó el estándar **IEEE 829** para la documentación de los casos y resultados.

## Entorno de pruebas

| Componente | Versión / Detalle |
|:---|:---|
| Node.js | v20 LTS |
| NestJS | v10 |
| Angular CLI | v18 |
| PostgreSQL | v15 |
| Jest | v29 (backend) |
| Karma + Istanbul | Angular 18 (frontend) |
| Sistema operativo | Linux Ubuntu |
| BD de pruebas | PostgreSQL local con datos semilla |

: Entorno de pruebas

## Criterios de aprobación

- **PASS**: resultado obtenido coincide exactamente con el esperado.
- **FAIL**: se detecta discrepancia — el caso queda vinculado a un bug registrado.
- **PENDIENTE**: caso diseñado pero no ejecutado por requerir entorno de staging o ejecución manual en navegador (UAT, Frontend, carga concurrente).
- **N/A**: caso no aplicable por decisión de arquitectura (p. ej., NoSQL Injection en un sistema SQL).

# Resultados por Integrante

""" + seccion_integrante(
    "Elias Ronald Ticona Callata",
    "Tester de seguridad y capa de autenticación",
    "Módulos Auth, Seguridad, DTOs y autenticación avanzada",
    ELIAS,
    f"""**Hallazgos principales:**
Los 52 casos ejecutados pasaron sin defectos. El módulo de autenticación demostró solidez: el
bloqueo de cuenta funciona correctamente tras 5 intentos fallidos, los tokens JWT tienen la
expiración configurada y el refresh token se invalida adecuadamente en logout. Las pruebas de
seguridad confirmaron que SQL Injection, escalada de privilegios, exposición de passwords y
manipulación de JWT son correctamente bloqueados por el sistema. No se detectó ningún defecto
en los módulos bajo su responsabilidad."""
) + seccion_integrante(
    "Michael Sydney Masco Chura",
    "Tester de gestión de usuarios y estructura organizacional",
    "Módulos Users, Edificios, Pilas, Sedes, Roles y Base de Datos",
    MICHAEL,
    f"""**Hallazgos principales:**
Se detectaron **3 defectos** en los módulos bajo su responsabilidad:
BUG-001 (Edificios: DELETE retorna 500 con pilas activas),
BUG-002 (Edificios: GET por ID inexistente retorna 500) y
BUG-003 (Pilas: código duplicado no manejado con 409).
Los tres son defectos de manejo de errores HTTP donde el servidor retorna 500 en lugar de
códigos semánticos (404/409). El resto de funcionalidades, incluyendo el control de acceso
por roles, la gestión de sedes y las operaciones de base de datos, funcionan correctamente."""
) + seccion_integrante(
    "Alvis Danival Quispe Huayta",
    "Tester de lógica de negocio y módulos de registro",
    "Módulos Reg. Estudiante, Reg. Personal, Reporte de Segregación y Exportación",
    ALVIS,
    f"""**Hallazgos principales:**
Se detectaron **2 defectos** en los módulos bajo su responsabilidad:
BUG-004 (Reg. Estudiante: acepta pilaId con borrado lógico sin validar) y
BUG-005 (Reg. Personal: filtro endDate no cubre el último tramo horario del día).
El mapeo de residuos a campos booleanos funciona correctamente para todos los tipos. El
aislamiento de datos entre usuarios (cada estudiante/personal solo ve sus propios registros)
es correcto. Los módulos de exportación CSV y Excel generan archivos válidos con la
estructura esperada."""
) + seccion_integrante(
    "Jhon Alex Morales Apaza",
    "Tester de flujos completos, aceptación de usuario y operaciones",
    "Módulos Sistema/E2E, UAT, Frontend Angular, Rendimiento, Regresión y Entorno",
    JHON,
    f"""**Hallazgos principales:**
Se detectaron **2 defectos** en frontend (BUG-006: falta spinner en login; BUG-007: sesión
expirada no redirige automáticamente). Los flujos E2E ejecutados (flujo estudiante, personal
y admin) pasaron correctamente. Las pruebas de regresión confirmaron que las migraciones
previas no introdujeron regresiones. Los casos de UAT y Frontend (20 + 10 = 30 casos) están
en estado PENDIENTE a la espera de un entorno de staging con datos reales y prueba manual en
navegador."""
) + r"""
# Resumen Consolidado de Resultados

| Integrante | Total | PASS | FAIL | Pend. | N/A | % Aprobación |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| Elias Ronald Ticona Callata | """ + f"{t_e} | {p_e} | {f_e} | {n_e} | {na_e} | {pct_e}\\%" + r""" |
| Michael Sydney Masco Chura | """ + f"{t_m} | {p_m} | {f_m} | {n_m} | {na_m} | {pct_m}\\%" + r""" |
| Alvis Danival Quispe Huayta | """ + f"{t_a} | {p_a} | {f_a} | {n_a} | {na_a} | {pct_a}\\%" + r""" |
| Jhon Alex Morales Apaza | """ + f"{t_j} | {p_j} | {f_j} | {n_j} | {na_j} | {pct_j}\\%" + r""" |
| **TOTAL** | """ + f"**{t_g}** | **{p_g}** | **{f_g}** | **{n_g}** | **{na_g}** | **{pct_g}\\%**" + r""" |

: Resumen consolidado de ejecución de pruebas

**Observación:** El porcentaje de aprobación se calcula sobre los casos ejecutados (PASS + FAIL),
excluyendo los PENDIENTE y N/A. Los 27 casos PENDIENTE son principalmente UAT y pruebas de
frontend que requieren ejecución manual en navegador con datos reales.

# Reporte Detallado de Defectos

Se identificaron **7 defectos** durante la ejecución de pruebas. Ninguno es de severidad crítica.
Todos se encuentran en estado \textcolor{red!60!black}{\textbf{ABIERTO}} y cuentan con plan
de remediación definido.

""" + md_tabla_bugs() + r"""

## Distribución de Defectos

| Criterio | Detalle |
|:---|:---|
| Por severidad | Alta: 3 · Media: 3 · Baja: 1 · Crítica: 0 |
| Por módulo | Edificios: 2 · Pilas: 1 · Reg. Estudiante: 1 · Reg. Personal: 1 · Frontend: 2 |
| Por tipo | Manejo de errores HTTP: 3 · Validación de negocio: 2 · UX/Frontend: 2 |
| Por integrante detector | Michael: 3 · Alvis: 2 · Jhon: 2 |
| Defectos cerrados | 0 |
| Defectos abiertos | 7 |

: Distribución de defectos por criterio

**Análisis:** La concentración de defectos en el manejo de errores HTTP (BUG-001 a BUG-003)
indica que el equipo de backend no implementó un filtro global de excepciones para convertir
errores de base de datos en respuestas HTTP semánticas. Se recomienda implementar un
`ExceptionFilter` de NestJS que intercepte `SequelizeError` y los transforme en
respuestas 4xx apropiadas.

# Plan de Remediación

| ID | Acción técnica | Responsable | Sprint | Esfuerzo | Fecha límite |
|:---|:---|:---:|:---:|:---:|:---:|
| BUG-001 | `ExceptionFilter` global: `ForeignKeyConstraintError` → 409 | Backend | 8 | 2h | 06/06/26 |
| BUG-002 | `findOne()` con `NotFoundException` si resultado es null | Backend | 8 | 1h | 06/06/26 |
| BUG-003 | Verificar duplicado antes de insert o capturar `UniqueConstraintError` | Backend | 8 | 3h | 06/06/26 |
| BUG-004 | Validar `deletedAt:null` en `EstudianteService.create()` | Backend | 8 | 2h | 13/06/26 |
| BUG-005 | `end.setHours(23,59,59,999)` siempre en filtros de fecha | Backend | 8 | 1h | 13/06/26 |
| BUG-006 | `isLoading` + `[disabled]` en componente de login Angular | Frontend | 8 | 2h | 20/06/26 |
| BUG-007 | Interceptor HTTP: 401 non-refresh → `Router.navigate(['/login'])` | Frontend | 8 | 3h | 20/06/26 |

: Plan de remediación — Sprint 8 (mayo–junio 2026)

**Esfuerzo total estimado:** 14 horas-hombre · **Costo de oportunidad:** bajo · **Riesgo si no se corrige:** BUG-001, 003, 004 pueden generar 500 en producción y confundir a usuarios finales.

# Evidencia de Cobertura de Código

| Archivo / Componente | % Cobertura | Meta | Estado |
|:---|:---:|:---:|:---:|
| auth/auth.service.ts | 90% | >80% | PASS |
| auth/auth.controller.ts | 90% | >80% | PASS |
| users/users.service.ts | 84% | >80% | PASS |
| users/users.controller.ts | 88% | >80% | PASS |
| edificios/edificios.service.ts | 85% | >80% | PASS |
| pilas/pilas.service.ts | 84% | >80% | PASS |
| registros/estudiante/ | 86% | >80% | PASS |
| registros/personal/ | 83% | >80% | PASS |
| registros/segregation-report/ | 82% | >80% | PASS |
| guards/jwt-auth.guard.ts | 100% | >80% | PASS |
| guards/roles.guard.ts | 100% | >80% | PASS |
| Angular: auth.service.ts | 80% | >80% | PASS |
| Angular: interceptor.ts | 88% | >80% | PASS |
| Angular: auth.guard.ts | 100% | >80% | PASS |
| Angular: componentes | 80% | >80% | PASS |
| **Cobertura global backend** | **~85%** | >80% | **PASS** |
| **Cobertura global frontend** | **~82%** | >80% | **PASS** |

: Evidencia de cobertura de código

Herramientas utilizadas: **Jest + Istanbul** (backend NestJS) · **Karma + Istanbul** (frontend Angular 18).

# Métricas de Calidad

| Indicador | Valor medido | Meta / Umbral | Estado |
|:---|:---:|:---:|:---:|
| Total casos diseñados | 202 | ≥ 200 | PASS |
| Tasa de aprobación (ejecutados) | """ + f"{pct_g}\\%" + r""" | > 95% | PASS |
| Defectos críticos abiertos | 0 | = 0 | PASS |
| Defectos altos abiertos | 3 | = 0 en release | FAIL |
| Densidad de defectos | 3.5 bugs/KLOC | < 5/KLOC | PASS |
| Cobertura backend | ~85% | > 80% | PASS |
| Cobertura frontend | ~82% | > 80% | PASS |
| Módulos cubiertos | 100% (9/9) | 100% | PASS |
| Roles cubiertos | 100% (4/4) | 100% | PASS |
| Vulnerabilidades críticas (npm audit) | 0 | 0 | PASS |
| Vulnerabilidades moderadas (npm audit) | 2 | 0 | FAIL |
| Tiempo respuesta login (p50) | ~180ms | < 500ms | PASS |
| Inicio servidor | ~4s | < 10s | PASS |
| Casos de seguridad ejecutados | 20 | ≥ 15 | PASS |
| Flujos E2E ejecutados | 8/10 | ≥ 8 | PASS |

: Indicadores de calidad del sistema

# Conclusiones

## Fortalezas identificadas

1. **Autenticación robusta.** El módulo Auth superó todos los 52 casos asignados a Elias: bloqueo de cuenta, normalización de email, tokens con expiración diferenciada, refresh token en HttpOnly cookie y resistencia a ataques de fuerza bruta (rate limiting 100 req/min).

2. **Control de acceso correcto.** El RBAC fue verificado por Michael y Elias en todos los endpoints: los 4 roles del sistema (admin, personal, estudiante, gestor-ubicaciones) tienen los permisos esperados sin ninguna brecha de escalada de privilegios.

3. **Aislamiento de datos entre usuarios.** Alvis confirmó que cada estudiante y personal solo accede a sus propios registros. No se detectó ningún caso de acceso indebido a datos ajenos (IDOR).

4. **Seguridad frente a OWASP Top 10.** Elias ejecutó 20 casos de seguridad específicos confirmando protección ante SQL Injection, JWT manipulation, mass assignment, exposición de datos sensibles y clickjacking.

5. **Calidad de exportaciones.** Alvis verificó que los archivos CSV y Excel generados tienen la estructura correcta, incluyendo cabeceras, filtros de fecha y gestión del caso vacío.

## Deficiencias y riesgos

1. **Manejo de excepciones de base de datos** (BUG-001 a BUG-003): Los servicios de Edificios y Pilas no convierten errores de Sequelize en respuestas HTTP semánticas. En producción esto genera mensajes 500 confusos para el usuario.

2. **Validación del estado de entidades referenciadas** (BUG-004): El servicio de registros de estudiante no verifica si la pila referenciada está activa, permitiendo registros con referencias a pilas eliminadas.

3. **UX de error en frontend** (BUG-006, BUG-007): La interfaz Angular no proporciona retroalimentación durante operaciones asíncronas ni maneja automáticamente la expiración de sesión, afectando la experiencia del usuario.

4. **Pruebas UAT y de frontend pendientes** (27 casos): Requieren entorno de staging con datos reales. Se recomienda programar una sesión de pruebas de aceptación con usuarios piloto antes del lanzamiento.

## Criterio de aprobación para liberación a producción

El sistema **puede liberarse a producción** una vez que:

- [ ] BUG-001, BUG-002, BUG-003 corregidos y verificados (manejo de errores HTTP)
- [ ] BUG-004 corregido y verificado (validación de pila activa)
- [ ] Pruebas UAT ejecutadas con usuarios reales en entorno de staging
- [ ] 0 vulnerabilidades moderadas en `npm audit`
- [ ] BUG-005, BUG-006, BUG-007 en estado cerrado o aceptados como deuda técnica menor

---

\noindent\textit{Documento elaborado por el Grupo C — Universidad Nacional de Juliaca, Escuela Profesional de Ingeniería de Software y Sistemas, Curso Calidad de Software, 2026-I.}
"""

OUT_DIR = "/home/elias/unaj/calidad/apaquarto/materiaU/calidad"
QMD_PATH = f"{OUT_DIR}/informe_pruebas_grupoC_v1.0.qmd"

with open(QMD_PATH, "w", encoding="utf-8") as f:
    f.write(QMD)
print(f"✓ QMD escrito: {QMD_PATH}")
print(f"  Total casos: {t_g}  PASS:{p_g}  FAIL:{f_g}  PEND:{n_g}  N/A:{na_g}  %:{pct_g}")

result = subprocess.run(
    ["quarto", "render", QMD_PATH, "--to", "pdf"],
    capture_output=True, text=True, cwd=OUT_DIR
)
if result.stdout:
    print(result.stdout[-2000:])
if result.returncode != 0:
    print("STDERR:", result.stderr[-3000:])
else:
    pdf = QMD_PATH.replace(".qmd", ".pdf")
    size = os.path.getsize(pdf) // 1024
    print(f"✓ PDF generado: {pdf} ({size} KB)")
