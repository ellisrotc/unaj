#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para extraer imágenes del DOCX original
"""

import os
from docx import Document
from docx.oxml import parse_xml

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCX_ORIGINAL = os.path.join(BASE_DIR, "6.5.docx")
IMG_DIR = os.path.join(BASE_DIR, "imagenes_extraidas")

def extraer_imagenes():
    """Extrae las imágenes del DOCX"""
    
    # Crear directorio para imágenes
    os.makedirs(IMG_DIR, exist_ok=True)
    
    # Abrir documento
    doc = Document(DOCX_ORIGINAL)
    
    # Extraer imágenes
    contador = 0
    for rel in doc.part.rels.values():
        if "image" in rel.target_ref:
            contador += 1
            # Obtener la imagen
            image_data = rel.target_part.blob
            
            # Determinar extensión
            ext = rel.target_ref.split('.')[-1]
            
            # Guardar imagen
            img_path = os.path.join(IMG_DIR, f"captura_{contador}.{ext}")
            with open(img_path, 'wb') as f:
                f.write(image_data)
            
            print(f"✓ Imagen {contador} extraída: {img_path}")
    
    print(f"\nTotal de imágenes extraídas: {contador}")
    return contador

if __name__ == "__main__":
    extraer_imagenes()
