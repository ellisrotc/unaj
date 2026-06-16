#!/usr/bin/env python3
"""
Script para generar la presentación PowerPoint del trabajo de Redes II
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def crear_presentacion():
    """Crea la presentación PowerPoint"""
    
    # Crear presentación
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Colores corporativos
    COLOR_TITULO = RGBColor(0, 102, 204)  # Azul
    COLOR_SUBTITULO = RGBColor(68, 68, 68)  # Gris oscuro
    
    # Diapositiva 1: Portada
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # Título
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "Diseño de Red Empresarial"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.font.color.rgb = COLOR_TITULO
    title_para.alignment = PP_ALIGN.CENTER
    
    # Subtítulo
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.2), Inches(8), Inches(0.6))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Hotel Turístico Lago Titicaca"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(32)
    subtitle_para.font.color.rgb = COLOR_SUBTITULO
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    # Información del curso
    info_box = slide.shapes.add_textbox(Inches(2), Inches(4.5), Inches(6), Inches(2))
    info_frame = info_box.text_frame
    info_frame.text = """Redes II - 8.° Semestre
Ingeniería de Software y Sistemas

Integrantes:
• Jhon Alex Morales Apaza
• Elias Ronald Ticona Callata

Docente: Leibnihtz Abrahan Ayamamani Choque
Universidad Nacional de Juliaca
Junio 2026"""
    for para in info_frame.paragraphs:
        para.font.size = Pt(14)
        para.alignment = PP_ALIGN.CENTER
    
    # Diapositiva 2: La Organización
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "La Organización"
    title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITULO
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Hotel Turístico Lago Titicaca S.A.C."
    
    p = tf.add_paragraph()
    p.text = "• Sector: Hotelería y Turismo"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "• 3 sedes en la región Puno"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "• 85 usuarios permanentes"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "• 80 habitaciones"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "• Servicios: Hospedaje, restaurante, eventos, tours"
    p.level = 0
    
    # Diapositiva 3: Problemática Actual
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Problemática Actual"
    title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITULO
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Desafíos Tecnológicos:"
    
    p = tf.add_paragraph()
    p.text = "• Ancho de banda limitado (10 Mbps compartido)"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "• Red no segmentada - todos en la misma red"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "• Sin redundancia - caída deja sin servicio"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "• WiFi deficiente - quejas de huéspedes"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "• Sin monitoreo de red"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "• Seguridad básica - sin firewall robusto"
    p.level = 0
    
    # Diapositiva 4: Necesidades Identificadas
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Necesidades Identificadas"
    title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITULO
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Servicios de Red Requeridos:"
    
    servicios = [
        "Internet corporativo de alta velocidad",
        "WiFi segmentado (corporativo + huéspedes)",
        "Sistema de cámaras IP (CCTV)",
        "Telefonía IP (VoIP)",
        "Servidores internos (PMS, archivos, ERP)",
        "Red de gestión para equipos",
        "Conexión VPN entre sedes"
    ]
    
    for servicio in servicios:
        p = tf.add_paragraph()
        p.text = f"• {servicio}"
        p.level = 0
    
    # Diapositiva 5: Arquitectura Propuesta
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Arquitectura Propuesta"
    title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITULO
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Modelo Jerárquico de Tres Capas:"
    
    p = tf.add_paragraph()
    p.text = "Capa de Borde/Perímetro"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Firewall NGFW + Doble ISP (redundancia)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Capa Core/Distribución"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Switch L3 central - Inter-VLAN routing"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Capa de Acceso"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Switches L2 con PoE por piso/área"
    p.level = 1
    
    # Diapositiva 6: Plan de VLANs
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Plan de VLANs"
    title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITULO
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "11 VLANs Configuradas:"
    tf.paragraphs[0].font.size = Pt(18)
    
    vlans = [
        "VLAN 10: Administración (10.20.10.0/24)",
        "VLAN 20: Recepción (10.20.20.0/24)",
        "VLAN 40: Servidores (10.20.40.0/24)",
        "VLAN 50: VoIP (10.20.50.0/24)",
        "VLAN 60: Cámaras (10.20.60.0/24)",
        "VLAN 70: WiFi Corporativo (10.20.70.0/23)",
        "VLAN 80: WiFi Huéspedes (10.20.80.0/22)",
        "VLAN 99: Gestión (10.20.99.0/24)"
    ]
    
    for vlan in vlans:
        p = tf.add_paragraph()
        p.text = f"• {vlan}"
        p.level = 0
        p.font.size = Pt(14)
    
    # Diapositiva 7: Switching y Routing
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Switching y Routing"
    title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITULO
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Configuración de Red:"
    
    p = tf.add_paragraph()
    p.text = "Inter-VLAN Routing en Switch L3 Core"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Enlaces trunk 802.1Q entre switches"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Rutas estáticas para VPN a sucursal"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Spanning Tree para prevenir loops"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "QoS para priorizar VoIP"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Consideración de OSPF para crecimiento futuro"
    p.level = 0
    
    # Diapositiva 8: Seguridad
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Seguridad de Red"
    title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITULO
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Medidas de Seguridad Implementadas:"
    
    p = tf.add_paragraph()
    p.text = "Firewall NGFW con IPS/IDS integrado"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "WiFi huéspedes completamente aislado"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "VPN IPSec AES-256 para sucursal"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "ACLs entre VLANs para control de acceso"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "VLAN de gestión separada (SSH only)"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "DMZ para servicios públicos"
    p.level = 0
    
    # Diapositiva 9: Equipos Seleccionados
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Equipos Seleccionados"
    title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITULO
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Hardware Propuesto:"
    
    equipos = [
        "Firewall: FortiGate 100F (NGFW)",
        "Switch Core: Cisco Catalyst 9300-24P (L3)",
        "Switches Acceso: Cisco 2960-X 24PS (6 unidades)",
        "Access Points: Ubiquiti UniFi AC Pro (12 unidades)",
        "Cámaras IP: Hikvision 4MP (20 unidades)",
        "Telefonía: 3CX + Yealink T42S (40 teléfonos)",
        "Servidores: Dell PowerEdge R450 + Synology NAS"
    ]
    
    for equipo in equipos:
        p = tf.add_paragraph()
        p.text = f"• {equipo}"
        p.level = 0
    
    # Diapositiva 10: Costos
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Análisis de Costos"
    title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITULO
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Inversión Requerida:"
    tf.paragraphs[0].font.size = Pt(20)
    tf.paragraphs[0].font.bold = True
    
    p = tf.add_paragraph()
    p.text = "CAPEX (Inversión Inicial)"
    p.level = 0
    p.font.bold = True
    p.font.size = Pt(18)
    
    p = tf.add_paragraph()
    p.text = "USD 47,800"
    p.level = 1
    p.font.size = Pt(24)
    p.font.color.rgb = RGBColor(0, 128, 0)
    
    p = tf.add_paragraph()
    p.text = "OPEX (Costos Operativos Mensuales)"
    p.level = 0
    p.font.bold = True
    p.font.size = Pt(18)
    
    p = tf.add_paragraph()
    p.text = "USD 630/mes (USD 7,560/año)"
    p.level = 1
    p.font.size = Pt(20)
    
    p = tf.add_paragraph()
    p.text = "Alternativa económica disponible: USD 28,000"
    p.level = 0
    p.font.size = Pt(14)
    
    # Diapositiva 11: Beneficios
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Beneficios de la Solución"
    title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITULO
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Ventajas Clave:"
    
    beneficios = [
        "Alta disponibilidad con doble ISP",
        "Seguridad robusta para datos sensibles",
        "Escalabilidad para crecimiento futuro",
        "Mejor experiencia para huéspedes (WiFi)",
        "Gestión centralizada de la red",
        "Reducción de tiempos de inactividad",
        "Cumplimiento de estándares de seguridad"
    ]
    
    for beneficio in beneficios:
        p = tf.add_paragraph()
        p.text = f"✓ {beneficio}"
        p.level = 0
        p.font.color.rgb = RGBColor(0, 128, 0)
    
    # Diapositiva 12: Conclusiones
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Conclusiones"
    title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITULO
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Resumen Ejecutivo:"
    
    p = tf.add_paragraph()
    p.text = "Diseño integral que cubre todas las necesidades"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Segmentación efectiva con 11 VLANs"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Seguridad robusta multicapa"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Alta disponibilidad y redundancia"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Solución escalable y preparada para el futuro"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Inversión viable: USD 47,800 + USD 630/mes"
    p.level = 0
    
    # Diapositiva 13: Preguntas
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Título centrado
    title_box = slide.shapes.add_textbox(Inches(1), Inches(3), Inches(8), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "¿Preguntas?"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = COLOR_TITULO
    title_para.alignment = PP_ALIGN.CENTER
    
    # Información de contacto
    contact_box = slide.shapes.add_textbox(Inches(2), Inches(5.5), Inches(6), Inches(1))
    contact_frame = contact_box.text_frame
    contact_frame.text = "Gracias por su atención"
    contact_para = contact_frame.paragraphs[0]
    contact_para.font.size = Pt(24)
    contact_para.alignment = PP_ALIGN.CENTER
    
    # Guardar presentación
    prs.save('presentacion_red_hotel.pptx')
    print("✅ Presentación generada: presentacion_red_hotel.pptx")

if __name__ == "__main__":
    try:
        crear_presentacion()
    except ImportError:
        print("❌ Error: python-pptx no está instalado")
        print("   Instala con: pip install python-pptx")
    except Exception as e:
        print(f"❌ Error al generar presentación: {e}")
