# Guía del Ejemplo 6.5 - ProModel

## Archivos Generados

### Documentos Principales
1. **Guia_Ejemplo_6_5_ProModel.docx** - Guía completa en formato Word
2. **Guia_Ejemplo_6_5_ProModel.pdf** - Guía completa en formato PDF

### Scripts de Generación
- `generar_guia_6_5.py` - Script para generar el documento DOCX
- `generar_pdf_directo.py` - Script para generar el documento PDF
- `convertir_a_pdf.py` - Script auxiliar para conversión DOCX a PDF

### Recursos
- `UNAJ.png` - Logo de la Universidad Nacional de Juliaca
- `EPISS.png` - Logo de la Escuela Profesional de Ingeniería de Software y Sistemas
- `simul6-5.pdf` - Documento original del ejercicio

## Contenido de la Guía

La guía incluye:

### 1. Portada Profesional
- Logo de la UNAJ
- Logo de la carrera (EPISS)
- Información del curso: Simulación de Sistemas
- Docente: McS. Samuel Quispe Mamani
- Estudiante: Elias Ronald Ticona Callata

### 2. Descripción del Problema
- Proceso de manufactura con 2 tornos
- Parámetros del sistema (tiempos, tasas de llegada)
- Objetivo de la simulación

### 3. Procedimiento Paso a Paso (8 Pasos)
1. Definir las Localizaciones
2. Definir la Entidad
3. Programar las Llegadas
4. Configurar el Procesamiento y Ruteo
5. Configurar el Procesamiento en los Tornos
6. Configurar Opciones de Simulación
7. Ejecutar la Simulación
8. Analizar Resultados

### 4. Variante con Regla Probabilística
- Modificación para distribuir 30% y 70% entre tornos
- Instrucciones detalladas para implementar

### 5. Otras Reglas de Ruteo
- Tabla completa con 13 reglas disponibles en ProModel
- Descripción de cada regla

### 6. Conclusiones
- 5 conclusiones sobre el uso de reglas de ruteo

### 7. Referencias
- Bibliografía técnica sobre ProModel

## Características

✓ Formato profesional con portada institucional
✓ Tablas organizadas con información técnica
✓ Instrucciones paso a paso detalladas
✓ Notas explicativas en cada sección
✓ Formato compatible con estándares académicos

## Cómo Regenerar los Documentos

### Para regenerar el DOCX:
```bash
python3 generar_guia_6_5.py
```

### Para regenerar el PDF:
```bash
python3 generar_pdf_directo.py
```

## Requisitos

- Python 3.x
- python-docx (para DOCX)
- reportlab (para PDF)

Instalar dependencias:
```bash
pip install python-docx reportlab
```

---
**Fecha de generación:** Junio 2026
**Curso:** Simulación de Sistemas
**Universidad Nacional de Juliaca**
