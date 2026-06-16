#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para convertir el DOCX a PDF
"""

import os
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCX_FILE = os.path.join(BASE_DIR, "Guia_Ejemplo_6_5_ProModel.docx")
PDF_FILE = os.path.join(BASE_DIR, "Guia_Ejemplo_6_5_ProModel.pdf")

def convertir_con_pandoc():
    """Intenta convertir usando pandoc"""
    try:
        cmd = [
            'pandoc',
            DOCX_FILE,
            '-o', PDF_FILE,
            '--pdf-engine=xelatex',
            '-V', 'geometry:margin=1in'
        ]
        subprocess.run(cmd, check=True)
        print(f"✓ PDF generado exitosamente con pandoc!")
        print(f"  Archivo: {PDF_FILE}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"No se pudo usar pandoc: {e}")
        return False

def convertir_con_unoconv():
    """Intenta convertir usando unoconv"""
    try:
        cmd = ['unoconv', '-f', 'pdf', '-o', PDF_FILE, DOCX_FILE]
        subprocess.run(cmd, check=True)
        print(f"✓ PDF generado exitosamente con unoconv!")
        print(f"  Archivo: {PDF_FILE}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"No se pudo usar unoconv: {e}")
        return False

def main():
    """Función principal"""
    print("Intentando convertir DOCX a PDF...")
    print(f"Archivo origen: {DOCX_FILE}")
    
    if not os.path.exists(DOCX_FILE):
        print(f"ERROR: No se encuentra el archivo {DOCX_FILE}")
        return
    
    # Intentar con pandoc primero
    if convertir_con_pandoc():
        return
    
    # Intentar con unoconv
    if convertir_con_unoconv():
        return
    
    print("\n" + "="*70)
    print("NOTA: No se pudo generar el PDF automáticamente.")
    print("El archivo DOCX ha sido generado exitosamente.")
    print("\nPara generar el PDF, puede:")
    print("1. Abrir el archivo DOCX en Microsoft Word o LibreOffice")
    print("2. Usar 'Archivo > Exportar como PDF' o 'Guardar como PDF'")
    print("\nO instalar una de estas herramientas:")
    print("  - LibreOffice: sudo apt install libreoffice-writer")
    print("  - Pandoc: sudo apt install pandoc texlive-xetex")
    print("  - Unoconv: sudo apt install unoconv")
    print("="*70)

if __name__ == "__main__":
    main()
