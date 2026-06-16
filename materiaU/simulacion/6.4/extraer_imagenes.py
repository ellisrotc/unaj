#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para extraer imágenes del archivo 6.4.docx
"""

import os
import zipfile
from shutil import copyfile

def extraer_imagenes_docx(docx_path, output_dir):
    """Extrae imágenes de un archivo DOCX"""
    
    # Crear directorio de salida
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # El DOCX es un archivo ZIP
    with zipfile.ZipFile(docx_path, 'r') as zip_ref:
        # Listar todos los archivos
        file_list = zip_ref.namelist()
        
        # Buscar imágenes en word/media/
        image_files = [f for f in file_list if f.startswith('word/media/')]
        
        print(f"Encontradas {len(image_files)} imágenes")
        
        # Extraer cada imagen
        for i, img_file in enumerate(image_files, 1):
            # Obtener extensión
            ext = os.path.splitext(img_file)[1]
            
            # Extraer imagen
            img_data = zip_ref.read(img_file)
            
            # Guardar con nombre secuencial
            output_path = os.path.join(output_dir, f"captura_{i}{ext}")
            with open(output_path, 'wb') as f:
                f.write(img_data)
            
            print(f"  ✓ Extraída: captura_{i}{ext}")
    
    print(f"\n✓ Imágenes extraídas en: {output_dir}")

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DOCX_FILE = os.path.join(BASE_DIR, "6.4.docx")
    OUTPUT_DIR = os.path.join(BASE_DIR, "imagenes_extraidas")
    
    print("Extrayendo imágenes del archivo 6.4.docx...")
    extraer_imagenes_docx(DOCX_FILE, OUTPUT_DIR)
