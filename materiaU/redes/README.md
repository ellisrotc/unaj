# Trabajo Integrador - Diseño de Red Empresarial

**Materia:** Redes II - 8.° Ciclo  
**Docente:** Leibnihtz Abrahan Ayamamani Choque  
**Institución:** Universidad Nacional de Juliaca  
**Semestre:** 2026-1

## 📋 Descripción del Proyecto

Este trabajo presenta un diseño completo de red empresarial para el **Hotel Turístico Lago Titicaca**, una empresa del sector hotelero ubicada en la región Puno. El diseño incluye:

- Arquitectura de red jerárquica (Core/Distribución/Acceso)
- Plan de VLANs y direccionamiento IP
- Configuración de switching y routing
- Seguridad de red (Firewall, ACLs, VPN)
- Selección de equipos con justificación técnica
- Análisis de costos (CAPEX y OPEX)

## 📁 Archivos Incluidos

```
materiaU/redes/
├── README.md                          # Este archivo
├── trabajo_red_empresarial.qmd        # Documento principal (Quarto Markdown)
├── diagrama_red_hotel.xml             # Diagrama de red para draw.io
├── configuraciones_equipos.txt        # Configuraciones de ejemplo
├── generar_pdf.py                     # Script para generar el PDF
├── TrabajoGrupal.pdf                  # Formato del trabajo (referencia)
└── Luis Aguilar_Tesis_Titulo_Profesional_2020.pdf  # Trabajo similar (referencia)
```

## 🚀 Cómo Usar Este Proyecto

### 1. Personalizar el Documento

Edita el archivo `trabajo_red_empresarial.qmd` y modifica:

- **Línea 4-5:** Agrega el número de grupo y nombres de integrantes
- **Sección 1:** Puedes cambiar la organización elegida (actualmente es un hotel)
- **Sección 4:** Ajusta el plan de VLANs según tus necesidades
- **Sección 6:** Modifica la selección de equipos y costos

### 2. Generar el PDF

#### Opción A: Usando el script Python

```bash
cd materiaU/redes
python3 generar_pdf.py
```

#### Opción B: Usando Quarto directamente

```bash
cd materiaU/redes
quarto render trabajo_red_empresarial.qmd --to pdf
```

**Requisitos:**
- Quarto instalado: https://quarto.org/docs/get-started/
- LaTeX instalado (para generación de PDF)

### 3. Abrir el Diagrama en draw.io

1. Ve a https://app.diagrams.net/ (o usa la aplicación de escritorio)
2. Abre el archivo `diagrama_red_hotel.xml`
3. Edita el diagrama según tus necesidades
4. Exporta como imagen (PNG/JPG) para incluir en presentaciones

### 4. Usar las Configuraciones

El archivo `configuraciones_equipos.txt` contiene ejemplos de configuración para:

- Switch Core L3 (Cisco Catalyst 9300)
- Switch de Acceso (Cisco Catalyst 2960-X)
- Firewall FortiGate 100F
- VPN IPSec
- Access Points UniFi
- Servidor DHCP/DNS

Puedes copiar y adaptar estas configuraciones para tu simulación en Packet Tracer.

## 📊 Contenido del Trabajo

### 1. Descripción de la Organización
- Información general del hotel
- Ubicaciones y usuarios
- Servicios principales

### 2. Necesidades de Red
- Internet corporativo
- WiFi segmentado (corporativo + huéspedes)
- Cámaras IP (CCTV)
- Telefonía IP (VoIP)
- Servidores internos
- Conexión entre sedes (VPN)

### 3. Diseño Lógico de Red
- Arquitectura jerárquica
- Topología de red
- Diagrama detallado

### 4. Plan de VLANs y Direccionamiento IP
- 11 VLANs configuradas
- Esquema de direccionamiento completo
- Justificación de segmentación

### 5. Switching y Routing
- Configuración de VLANs
- Inter-VLAN routing
- Rutas estáticas para VPN
- Consideración de OSPF para crecimiento

### 6. Seguridad Básica de Red
- Firewall NGFW con zonas
- WiFi huéspedes aislado
- VPN IPSec para sucursal
- ACLs entre VLANs

### 7. Selección de Equipos
- Firewall FortiGate 100F
- Switch Core Cisco Catalyst 9300
- Switches de acceso Cisco 2960-X
- Access Points UniFi AC Pro
- Cámaras Hikvision
- Servidores Dell y Synology

### 8. Costos
- **CAPEX:** USD 47,800
- **OPEX:** USD 630/mes
- Alternativa económica: USD 28,000

### 9. Simulación en Packet Tracer (Opcional)
- Configuraciones implementadas
- Pruebas realizadas
- Resultados

### 10. Presentación y Defensa Técnica
- Estructura de presentación (10-15 min)
- Distribución de participación
- Preguntas técnicas esperadas

## 🎯 Criterios de Evaluación

| Criterio | Peso | Descripción |
|----------|------|-------------|
| Análisis del caso | 15% | Identifica organización, usuarios, servicios |
| Diseño lógico | 20% | Arquitectura coherente y bien estructurada |
| Plan de IP/VLANs | 15% | Subredes, VLANs y justificación |
| Switching y routing | 15% | VLAN, trunk, inter-VLAN routing |
| Seguridad | 15% | Segmentación, firewall, VPN, ACLs |
| Selección de equipos | 10% | Equipos adecuados con justificación |
| Presentación | 10% | Claridad y defensa técnica |

**Total:** 40% de la Unidad (100 puntos internos)

## 💡 Consejos para la Presentación

1. **Practica tu parte:** Cada integrante debe dominar su sección
2. **Usa el diagrama:** Apóyate en el diagrama visual para explicar
3. **Prepara respuestas:** Revisa las preguntas técnicas esperadas
4. **Tiempo:** Respeta el límite de 10-15 minutos
5. **Profesionalismo:** Viste formal y mantén contacto visual

## 🔧 Simulación Opcional en Packet Tracer

Para obtener puntos extra, puedes simular parte de la red:

1. Crea la topología Core-Distribución
2. Configura VLANs y trunk
3. Implementa inter-VLAN routing
4. Configura OSPF (opcional)
5. Prueba conectividad entre VLANs
6. Verifica aislamiento de WiFi huéspedes

**Archivo sugerido:** `hotel_red_simulacion.pkt`

## 📚 Referencias Utilizadas

1. Cisco Systems - Campus Network Design Guide
2. Fortinet - FortiGate NGFW Datasheet
3. IEEE 802.1Q - Virtual LANs Standard
4. Tanenbaum & Wetherall - Computer Networks (6th ed.)
5. Odom - CCNA 200-301 Official Cert Guide
6. Aguilar, L. (2020) - Tesis sobre Red Privada de Telecomunicaciones

## ✅ Checklist de Entrega

Antes de entregar, verifica que tengas:

- [ ] Documento PDF (8-12 páginas)
- [ ] Diagrama lógico de red (draw.io, Visio o PowerPoint)
- [ ] Plan de direccionamiento IP y VLANs
- [ ] Presentación PowerPoint (10-15 min)
- [ ] Simulación Packet Tracer (opcional, para puntos extra)
- [ ] Todos los integrantes conocen el proyecto

## 🤝 Contribuciones

Este trabajo fue desarrollado como material de apoyo para estudiantes de Redes II. Puedes adaptarlo libremente para tu proyecto, pero recuerda:

- Personalizar la organización elegida
- Ajustar el diseño a tus necesidades específicas
- Justificar técnicamente todas tus decisiones
- Citar las fuentes utilizadas

## 📞 Soporte

Si tienes dudas sobre el proyecto:

1. Revisa el documento `TrabajoGrupal.pdf` (formato oficial)
2. Consulta la tesis de referencia para ver un ejemplo completo
3. Pregunta a tu docente en horario de clases
4. Trabaja en equipo con tus compañeros de grupo

## 📝 Licencia

Este material es de uso educativo para estudiantes de la Universidad Nacional de Juliaca.

---

**¡Éxito en tu trabajo!** 🎓

Recuerda: La clave está en entender el problema, diseñar una solución coherente y justificar técnicamente cada decisión.
