# Arquitectura de Plataforma de Práctica Online - Idioma Portugués

## 1. Resumen Ejecutivo

Este documento describe la arquitectura propuesta para una plataforma de práctica online de idioma portugués, inspirada en sistemas como Pearson English Dashboard. La plataforma permitirá a estudiantes practicar habilidades lingüísticas mediante ejercicios interactivos, seguimiento de progreso y gestión de contenidos educativos.

---

## 2. Análisis de Referencia: Pearson English Dashboard

### 2.1 Características Observadas
- **Dashboard centralizado** con vista de productos y clases
- **Sistema de autenticación** robusto
- **Gestión de productos educativos** (ej: Speakout 3rd Edition)
- **Integración con Pearson English Connect**
- **Sistema de notificaciones**
- **Configuración multiidioma**
- **Interfaz responsive** y moderna
- **Filtros y búsqueda** de contenidos

### 2.2 Funcionalidades Clave Identificadas
1. Autenticación y gestión de usuarios
2. Dashboard personalizado por estudiante
3. Catálogo de productos/cursos
4. Sistema de clases virtuales
5. Seguimiento de progreso
6. Notificaciones en tiempo real
7. Soporte multiidioma

---

## 3. Arquitectura Propuesta

### 3.1 Arquitectura General

```
┌─────────────────────────────────────────────────────────────┐
│                     CAPA DE PRESENTACIÓN                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Web App    │  │  Mobile App  │  │  Admin Panel │      │
│  │  (React/Vue) │  │(React Native)│  │   (React)    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                      API GATEWAY (Kong/AWS)                  │
│              Autenticación, Rate Limiting, Logging           │
└─────────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        ▼                   ▼                   ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│   Auth       │   │   Learning   │   │   Content    │
│   Service    │   │   Service    │   │   Service    │
│  (Node.js)   │   │  (Python)    │   │  (Node.js)   │
└──────────────┘   └──────────────┘   └──────────────┘
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│  PostgreSQL  │   │   MongoDB    │   │      S3      │
│   (Users)    │   │  (Progress)  │   │   (Media)    │
└──────────────┘   └──────────────┘   └──────────────┘
```

---

## 4. Stack Tecnológico Recomendado

### 4.1 Frontend

#### Opción 1: React + TypeScript (Recomendado)
```javascript
// Stack Principal
- React 18+
- TypeScript
- Redux Toolkit / Zustand (State Management)
- React Router v6
- TailwindCSS / Material-UI
- Axios / React Query
- Socket.io-client (Real-time)
- i18next (Internacionalización)
```

**Ventajas:**
- Ecosistema maduro y amplia comunidad
- Excelente rendimiento
- Componentes reutilizables
- TypeScript para mayor seguridad de tipos

#### Opción 2: Vue 3 + TypeScript
```javascript
// Stack Alternativo
- Vue 3 (Composition API)
- TypeScript
- Pinia (State Management)
- Vue Router
- Vuetify / PrimeVue
- Axios
- Socket.io-client
```

### 4.2 Backend

#### Microservicios Propuestos

**1. Authentication Service (Node.js + Express)**
```javascript
// Tecnologías
- Node.js 18+ LTS
- Express.js
- Passport.js / JWT
- bcrypt
- PostgreSQL
- Redis (Sessions)
```

**Responsabilidades:**
- Registro y login de usuarios
- Gestión de sesiones
- OAuth2 / SSO
- Recuperación de contraseñas
- Roles y permisos

**2. Learning Service (Python + FastAPI)**
```python
# Tecnologías
- Python 3.11+
- FastAPI
- SQLAlchemy
- Pydantic
- MongoDB
- Celery (Tasks)
- Redis (Cache)
```

**Responsabilidades:**
- Gestión de ejercicios y actividades
- Evaluación de respuestas
- Algoritmos de aprendizaje adaptativo
- Generación de reportes de progreso
- Sistema de gamificación

**3. Content Management Service (Node.js + Express)**
```javascript
// Tecnologías
- Node.js 18+
- Express.js
- Multer (File uploads)
- Sharp (Image processing)
- FFmpeg (Audio/Video processing)
- AWS S3 / MinIO
```

**Responsabilidades:**
- Gestión de contenido multimedia
- Cursos y lecciones
- Biblioteca de recursos
- Versionado de contenidos

**4. Notification Service (Node.js + Socket.io)**
```javascript
// Tecnologías
- Node.js
- Socket.io
- Redis Pub/Sub
- Firebase Cloud Messaging
- SendGrid / AWS SES (Email)
```

**Responsabilidades:**
- Notificaciones en tiempo real
- Emails transaccionales
- Push notifications
- Recordatorios programados

### 4.3 Bases de Datos

**PostgreSQL (Relacional)**
```sql
-- Para datos estructurados
- Usuarios y perfiles
- Cursos y lecciones
- Inscripciones
- Transacciones
```

**MongoDB (NoSQL)**
```javascript
// Para datos flexibles
- Progreso de estudiantes
- Respuestas de ejercicios
- Logs de actividad
- Configuraciones dinámicas
```

**Redis (Cache & Sessions)**
```
- Sesiones de usuario
- Cache de consultas frecuentes
- Rate limiting
- Pub/Sub para real-time
```

### 4.4 Infraestructura

#### Opción Cloud: AWS
```yaml
Servicios:
  - EC2 / ECS: Hosting de microservicios
  - RDS: PostgreSQL gestionado
  - DocumentDB: MongoDB compatible
  - ElastiCache: Redis gestionado
  - S3: Almacenamiento de archivos
  - CloudFront: CDN
  - Route 53: DNS
  - ALB: Load Balancer
  - CloudWatch: Monitoring
  - Cognito: Autenticación (opcional)
```

#### Opción Alternativa: Docker + Kubernetes
```yaml
Componentes:
  - Docker: Containerización
  - Kubernetes: Orquestación
  - Helm: Package manager
  - Ingress NGINX: Routing
  - Prometheus + Grafana: Monitoring
  - ELK Stack: Logging
```

### 4.5 DevOps & CI/CD

```yaml
Pipeline:
  Version Control: Git + GitHub/GitLab
  CI/CD: 
    - GitHub Actions
    - GitLab CI
    - Jenkins
  
  Testing:
    - Jest (Frontend)
    - Pytest (Backend)
    - Cypress (E2E)
    - Postman/Newman (API)
  
  Quality:
    - ESLint / Prettier
    - SonarQube
    - Dependabot
  
  Deployment:
    - Docker
    - Kubernetes
    - Terraform (IaC)
```

---

## 5. Modelo de Datos

### 5.1 PostgreSQL Schema

```sql
-- Usuarios
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    role VARCHAR(50) DEFAULT 'student',
    language_preference VARCHAR(10) DEFAULT 'pt',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP,
    is_active BOOLEAN DEFAULT true
);

-- Cursos
CREATE TABLE courses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    description TEXT,
    level VARCHAR(50), -- A1, A2, B1, B2, C1, C2
    language VARCHAR(10) DEFAULT 'pt',
    thumbnail_url VARCHAR(500),
    is_published BOOLEAN DEFAULT false,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Lecciones
CREATE TABLE lessons (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    course_id UUID REFERENCES courses(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    order_index INTEGER,
    duration_minutes INTEGER,
    content_type VARCHAR(50), -- video, audio, text, interactive
    content_url VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Ejercicios
CREATE TABLE exercises (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lesson_id UUID REFERENCES lessons(id) ON DELETE CASCADE,
    type VARCHAR(50), -- multiple_choice, fill_blank, speaking, listening
    question TEXT NOT NULL,
    options JSONB, -- Para opciones múltiples
    correct_answer TEXT,
    points INTEGER DEFAULT 10,
    difficulty VARCHAR(20), -- easy, medium, hard
    order_index INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Inscripciones
CREATE TABLE enrollments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    course_id UUID REFERENCES courses(id) ON DELETE CASCADE,
    enrolled_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP,
    progress_percentage DECIMAL(5,2) DEFAULT 0.00,
    status VARCHAR(50) DEFAULT 'active', -- active, completed, paused
    UNIQUE(user_id, course_id)
);

-- Índices para optimización
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_enrollments_user ON enrollments(user_id);
CREATE INDEX idx_lessons_course ON lessons(course_id);
CREATE INDEX idx_exercises_lesson ON exercises(lesson_id);
```

### 5.2 MongoDB Collections

```javascript
// Colección: student_progress
{
  _id: ObjectId,
  userId: UUID,
  courseId: UUID,
  lessonId: UUID,
  exerciseId: UUID,
  attempts: [
    {
      attemptNumber: 1,
      answer: "respuesta del estudiante",
      isCorrect: true,
      score: 10,
      timeSpent: 45, // segundos
      timestamp: ISODate("2024-01-15T10:30:00Z")
    }
  ],
  totalScore: 85,
  completedAt: ISODate("2024-01-15T11:00:00Z"),
  lastAccessedAt: ISODate("2024-01-15T11:00:00Z")
}

// Colección: activity_logs
{
  _id: ObjectId,
  userId: UUID,
  action: "lesson_completed",
  resourceType: "lesson",
  resourceId: UUID,
  metadata: {
    score: 85,
    timeSpent: 1200,
    device: "web"
  },
  timestamp: ISODate("2024-01-15T10:30:00Z"),
  ipAddress: "192.168.1.1"
}

// Colección: achievements
{
  _id: ObjectId,
  userId: UUID,
  type: "streak",
  name: "7 Day Streak",
  description: "Completed lessons for 7 consecutive days",
  iconUrl: "/badges/streak-7.png",
  earnedAt: ISODate("2024-01-15T10:30:00Z"),
  points: 50
}
```

---

## 6. Funcionalidades Principales

### 6.1 Módulo de Estudiante

**Dashboard**
- Vista general de cursos activos
- Progreso visual (gráficos)
- Próximas lecciones
- Logros y badges
- Racha de días consecutivos

**Práctica de Ejercicios**
- Ejercicios de comprensión auditiva
- Ejercicios de lectura
- Práctica de gramática
- Ejercicios de vocabulario
- Práctica de conversación (con reconocimiento de voz)
- Ejercicios de escritura

**Seguimiento de Progreso**
- Estadísticas detalladas
- Historial de actividades
- Puntos fuertes y débiles
- Recomendaciones personalizadas

### 6.2 Módulo de Profesor/Administrador

**Gestión de Contenidos**
- Crear/editar cursos
- Crear/editar lecciones
- Crear/editar ejercicios
- Subir material multimedia
- Organizar contenido por niveles

**Gestión de Estudiantes**
- Ver lista de estudiantes
- Monitorear progreso individual
- Asignar cursos
- Generar reportes
- Comunicación con estudiantes

**Analytics**
- Dashboard de métricas
- Tasa de completación
- Tiempo promedio por lección
- Ejercicios más difíciles
- Engagement de usuarios

### 6.3 Características Avanzadas

**Aprendizaje Adaptativo**
```python
# Algoritmo básico de adaptación
def get_next_exercise(user_id, current_level):
    """
    Selecciona el siguiente ejercicio basado en el rendimiento
    """
    user_stats = get_user_statistics(user_id)
    
    if user_stats['accuracy'] > 0.85:
        # Usuario avanzado, aumentar dificultad
        return get_exercise(level=current_level + 1)
    elif user_stats['accuracy'] < 0.60:
        # Usuario con dificultades, reforzar nivel actual
        return get_exercise(level=current_level, type='review')
    else:
        # Usuario en nivel apropiado
        return get_exercise(level=current_level)
```

**Gamificación**
- Sistema de puntos (XP)
- Niveles de usuario
- Badges y logros
- Tablas de clasificación
- Desafíos diarios/semanales
- Rachas de estudio

**Reconocimiento de Voz**
```javascript
// Integración con Web Speech API
const recognition = new webkitSpeechRecognition();
recognition.lang = 'pt-BR';
recognition.continuous = false;

recognition.onresult = (event) => {
  const transcript = event.results[0][0].transcript;
  evaluatePronunciation(transcript, expectedAnswer);
};
```

---

## 7. APIs y Endpoints

### 7.1 Authentication API

```
POST   /api/v1/auth/register
POST   /api/v1/auth/login
POST   /api/v1/auth/logout
POST   /api/v1/auth/refresh-token
POST   /api/v1/auth/forgot-password
POST   /api/v1/auth/reset-password
GET    /api/v1/auth/verify-email/:token
```

### 7.2 User API

```
GET    /api/v1/users/me
PUT    /api/v1/users/me
GET    /api/v1/users/:id
PUT    /api/v1/users/:id/settings
GET    /api/v1/users/:id/progress
GET    /api/v1/users/:id/achievements
```

### 7.3 Courses API

```
GET    /api/v1/courses
GET    /api/v1/courses/:id
POST   /api/v1/courses (admin)
PUT    /api/v1/courses/:id (admin)
DELETE /api/v1/courses/:id (admin)
GET    /api/v1/courses/:id/lessons
POST   /api/v1/courses/:id/enroll
```

### 7.4 Learning API

```
GET    /api/v1/lessons/:id
GET    /api/v1/lessons/:id/exercises
POST   /api/v1/exercises/:id/submit
GET    /api/v1/exercises/:id/hint
GET    /api/v1/progress/dashboard
GET    /api/v1/progress/statistics
POST   /api/v1/progress/lesson-complete
```

### 7.5 Content API

```
POST   /api/v1/content/upload
GET    /api/v1/content/:id
DELETE /api/v1/content/:id
GET    /api/v1/content/signed-url/:id
```

---

## 8. Seguridad

### 8.1 Autenticación y Autorización

```javascript
// JWT Token Structure
{
  "header": {
    "alg": "RS256",
    "typ": "JWT"
  },
  "payload": {
    "sub": "user-uuid",
    "email": "user@example.com",
    "role": "student",
    "iat": 1516239022,
    "exp": 1516242622
  }
}
```

**Medidas de Seguridad:**
- Tokens JWT con expiración corta (15 min)
- Refresh tokens con rotación
- HTTPS obligatorio
- Rate limiting por IP
- CORS configurado correctamente
- Validación de entrada en todos los endpoints
- Sanitización de datos
- Protección contra SQL Injection
- Protección contra XSS
- CSRF tokens para formularios

### 8.2 Protección de Datos

```yaml
Medidas:
  - Encriptación de contraseñas: bcrypt (cost factor 12)
  - Datos sensibles en tránsito: TLS 1.3
  - Datos en reposo: Encriptación AES-256
  - Backups automáticos: Diarios con retención de 30 días
  - Logs de auditoría: Todas las acciones críticas
  - GDPR Compliance: Derecho al olvido implementado
```

---

## 9. Escalabilidad y Rendimiento

### 9.1 Estrategias de Escalabilidad

**Horizontal Scaling**
```yaml
Microservicios:
  - Cada servicio puede escalar independientemente
  - Load balancer distribuye tráfico
  - Auto-scaling basado en métricas (CPU, memoria, requests)

Base de Datos:
  - Read replicas para PostgreSQL
  - Sharding para MongoDB
  - Redis Cluster para cache distribuido
```

**Caching Strategy**
```javascript
// Niveles de cache
1. Browser Cache (Static assets)
2. CDN Cache (Images, videos, audio)
3. Application Cache (Redis)
   - User sessions: TTL 24h
   - Course catalog: TTL 1h
   - User progress: TTL 5min
4. Database Query Cache
```

### 9.2 Optimizaciones

**Frontend**
- Code splitting
- Lazy loading de componentes
- Image optimization (WebP, lazy loading)
- Service Workers para offline support
- Compression (Gzip/Brotli)

**Backend**
- Database indexing
- Query optimization
- Connection pooling
- Async processing (Celery/Bull)
- API response pagination
- GraphQL para queries eficientes (opcional)

---

## 10. Monitoreo y Observabilidad

### 10.1 Métricas Clave

```yaml
Application Metrics:
  - Request rate (req/s)
  - Response time (p50, p95, p99)
  - Error rate (%)
  - Active users
  - Concurrent connections

Business Metrics:
  - Daily Active Users (DAU)
  - Monthly Active Users (MAU)
  - Course completion rate
  - Average session duration
  - Exercise accuracy rate
  - User retention rate
```

### 10.2 Herramientas

```yaml
Monitoring:
  - Prometheus: Métricas
  - Grafana: Visualización
  - Sentry: Error tracking
  - New Relic / DataDog: APM

Logging:
  - ELK Stack (Elasticsearch, Logstash, Kibana)
  - CloudWatch Logs (AWS)
  - Structured logging (JSON format)

Alerting:
  - PagerDuty
  - Slack notifications
  - Email alerts
```

---

## 11. Plan de Implementación

### Fase 1: MVP (3-4 meses)
```
✓ Autenticación básica (email/password)
✓ Dashboard simple
✓ 1 curso de prueba con 5 lecciones
✓ Ejercicios básicos (multiple choice, fill blank)
✓ Seguimiento de progreso básico
✓ Panel de administración simple
```

### Fase 2: Funcionalidades Core (2-3 meses)
```
✓ Múltiples cursos y niveles
✓ Ejercicios avanzados (audio, video)
✓ Sistema de gamificación básico
✓ Reportes de progreso detallados
✓ Notificaciones por email
✓ Responsive design completo
```

### Fase 3: Características Avanzadas (3-4 meses)
```
✓ Reconocimiento de voz
✓ Aprendizaje adaptativo
✓ App móvil (React Native)
✓ Notificaciones push
✓ Sistema de logros completo
✓ Integración con redes sociales
✓ Modo offline
```

### Fase 4: Optimización y Escala (2-3 meses)
```
✓ Optimización de rendimiento
✓ Implementación de CDN
✓ Auto-scaling
✓ A/B testing framework
✓ Analytics avanzados
✓ Internacionalización completa
```

---

## 12. Estimación de Costos (AWS)

### 12.1 Infraestructura Mensual (Estimado)

```yaml
Compute:
  - EC2 (t3.medium x 3): $75
  - ECS Fargate: $100
  
Database:
  - RDS PostgreSQL (db.t3.medium): $70
  - DocumentDB (t3.medium): $80
  - ElastiCache Redis (cache.t3.micro): $15
  
Storage:
  - S3 (100GB): $3
  - CloudFront (1TB transfer): $85
  
Networking:
  - ALB: $25
  - Data Transfer: $50
  
Monitoring:
  - CloudWatch: $20
  
Total Estimado: ~$523/mes (para 1000 usuarios activos)
```

### 12.2 Costos de Desarrollo

```yaml
Equipo Mínimo:
  - 1 Full Stack Developer: 4 meses
  - 1 Frontend Developer: 3 meses
  - 1 Backend Developer: 3 meses
  - 1 UI/UX Designer: 2 meses
  - 1 QA Engineer: 2 meses
  - 1 DevOps Engineer: 2 meses (part-time)
  
Herramientas y Servicios:
  - GitHub/GitLab: $20/mes
  - Figma: $15/mes
  - Sentry: $26/mes
  - SendGrid: $20/mes
  - Domain + SSL: $50/año
```

---

## 13. Riesgos y Mitigaciones

| Riesgo | Impacto | Probabilidad | Mitigación |
|--------|---------|--------------|------------|
| Escalabilidad insuficiente | Alto | Media | Arquitectura de microservicios, auto-scaling |
| Problemas de rendimiento | Alto | Media | Caching agresivo, CDN, optimización de queries |
| Brechas de seguridad | Crítico | Baja | Auditorías de seguridad, penetration testing |
| Costos excesivos | Medio | Media | Monitoreo de costos, optimización continua |
| Baja adopción de usuarios | Alto | Media | UX research, beta testing, feedback continuo |
| Problemas de calidad de contenido | Medio | Media | Proceso de revisión, expertos en portugués |

---

## 14. Conclusiones y Recomendaciones

### 14.1 Recomendaciones Técnicas

1. **Comenzar con MVP**: Implementar funcionalidades core primero
2. **Arquitectura modular**: Facilita escalabilidad y mantenimiento
3. **Testing desde el inicio**: TDD para reducir bugs
4. **CI/CD temprano**: Automatizar despliegues desde fase 1
5. **Monitoreo proactivo**: Implementar observabilidad desde el inicio

### 14.2 Recomendaciones de Negocio

1. **Validar con usuarios reales**: Beta testing con grupo pequeño
2. **Contenido de calidad**: Invertir en buenos materiales didácticos
3. **Feedback continuo**: Iteración basada en datos de usuarios
4. **Marketing digital**: SEO, redes sociales, content marketing
5. **Modelo freemium**: Contenido básico gratis, premium de pago

### 14.3 Próximos Pasos

1. ✅ Validar arquitectura con equipo técnico
2. ⬜ Crear prototipos de UI/UX
3. ⬜ Definir contenido del curso piloto
4. ⬜ Configurar entorno de desarrollo
5. ⬜ Iniciar desarrollo del MVP
6. ⬜ Reclutar beta testers
7. ⬜ Lanzamiento MVP

---

## 15. Referencias y Recursos

### Documentación Técnica
- React: https://react.dev/
- FastAPI: https://fastapi.tiangolo.com/
- PostgreSQL: https://www.postgresql.org/docs/
- MongoDB: https://docs.mongodb.com/
- AWS: https://docs.aws.amazon.com/

### Herramientas de Desarrollo
- Figma (Design): https://www.figma.com/
- Postman (API Testing): https://www.postman.com/
- Docker: https://docs.docker.com/
- Kubernetes: https://kubernetes.io/docs/

### Aprendizaje y Mejores Prácticas
- 12 Factor App: https://12factor.net/
- Microservices Patterns: https://microservices.io/
- Web Speech API: https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API

---

**Documento creado:** Enero 2024  
**Versión:** 1.0  
**Autor:** Arquitectura de Software  
**Estado:** Propuesta Inicial
