#!/usr/bin/env python3
"""
Script para generar el PDF del trabajo de Redes II
Genera el documento a partir del archivo .qmd usando Quarto
"""

import subprocess
import sys
import os
from pathlib import Path

def generar_pdf():
    """Genera el PDF del trabajo usando Quarto"""
    
    # Archivo de entrada
    archivo_qmd = "trabajo_red_empresarial.qmd"
    
    # Verificar que existe el archivo
    if not os.path.exists(archivo_qmd):
        print(f"❌ Error: No se encuentra el archivo {archivo_qmd}")
        return False
    
    print(f"📄 Generando PDF desde {archivo_qmd}...")
    
    try:
        # Ejecutar Quarto para renderizar el PDF
        resultado = subprocess.run(
            ["quarto", "render", archivo_qmd, "--to", "pdf"],
            capture_output=True,
            text=True,
            check=True
        )
        
        print("✅ PDF generado exitosamente!")
        print(f"📁 Archivo: trabajo_red_empresarial.pdf")
        
        # Mostrar la salida si hay
        if resultado.stdout:
            print("\nSalida:")
            print(resultado.stdout)
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al generar el PDF:")
        print(e.stderr)
        return False
    except FileNotFoundError:
        print("❌ Error: Quarto no está instalado o no está en el PATH")
        print("   Instala Quarto desde: https://quarto.org/docs/get-started/")
        return False

def main():
    """Función principal"""
    print("=" * 60)
    print("  Generador de PDF - Trabajo de Redes II")
    print("  Hotel Turístico Lago Titicaca")
    print("=" * 60)
    print()
    
    # Cambiar al directorio del script
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Generar el PDF
    exito = generar_pdf()
    
    print()
    print("=" * 60)
    if exito:
        print("✅ Proceso completado exitosamente")
        print()
        print("Archivos generados:")
        print("  • trabajo_red_empresarial.pdf (Documento principal)")
        print("  • diagrama_red_hotel.xml (Diagrama para draw.io)")
        print("  • configuraciones_equipos.txt (Configuraciones de ejemplo)")
    else:
        print("❌ Hubo errores en el proceso")
        sys.exit(1)
    print("=" * 60)

if __name__ == "__main__":
    main()
