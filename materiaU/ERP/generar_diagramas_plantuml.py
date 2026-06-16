#!/usr/bin/env python3
"""
Genera todos los diagramas UML del ERP usando PlantUML Online Server.
Lee el archivo .puml, extrae cada diagrama, lo envía al servidor
y guarda los PNGs en una carpeta nueva.

Uso:
    python generar_diagramas_plantuml.py

Requisitos:
    pip install requests
"""

import os
import re
import requests
import zlib
import base64
import time
import sys

# ─── CONFIGURACIÓN ───────────────────────────────────────────────────────────

PUML_FILE = os.path.join(
    "/home/elias/unaj/calidad/apaquarto/materiaU/ERP/output/diagramas",
    "todos_diagramas.puml"
)
OUT_DIR = os.path.join(
    "/home/elias/unaj/calidad/apaquarto/materiaU/ERP",
    "diagramas_plantuml"
)

PLANTUML_SERVER = "https://www.plantuml.com/plantuml"
DELAY_SECONDS = 1  # Pausa entre cada diagrama para no saturar el servidor


# ─── ENCODING PLANTUML ───────────────────────────────────────────────────────

def plantuml_encode(text: str) -> str:
    """
    Codifica texto a formato PlantUML compressed (deflate + base64 custom).
    
    El servidor de PlantUML espera:
    https://www.plantuml.com/plantuml/png/<encoded>
    donde <encoded> es texto deflate comprimido + base64 custom.
    """
    compressed = zlib.compress(text.encode('utf-8'))
    # Quitar header (2 bytes) y checksum (4 bytes) de zlib
    compressed = compressed[2:-4]
    return _base64_encode(compressed)


def _base64_encode(data: bytes) -> str:
    """
    Base64 encoding custom de PlantUML.
    Usa el alfabeto: 0-9, A-Z, a-z, -, _
    
    Referencia: https://plantuml.com/es/code-command-line-advanced
    """
    alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
    result = []
    
    i = 0
    while i < len(data):
        if i + 2 < len(data):
            b = (data[i] << 16) | (data[i+1] << 8) | data[i+2]
            result.append(alphabet[(b >> 18) & 0x3F])
            result.append(alphabet[(b >> 12) & 0x3F])
            result.append(alphabet[(b >> 6) & 0x3F])
            result.append(alphabet[b & 0x3F])
            i += 3
        elif i + 1 < len(data):
            b = (data[i] << 16) | (data[i+1] << 8)
            result.append(alphabet[(b >> 18) & 0x3F])
            result.append(alphabet[(b >> 12) & 0x3F])
            result.append(alphabet[(b >> 6) & 0x3F])
            i += 2
        else:
            b = data[i] << 16
            result.append(alphabet[(b >> 18) & 0x3F])
            result.append(alphabet[(b >> 12) & 0x3F])
            i += 1
    
    return ''.join(result)


# ─── EXTRACCIÓN DE DIAGRAMAS DESDE .PUML ─────────────────────────────────────

def extract_diagrams(puml_path: str):
    """
    Lee el archivo .puml y extrae cada bloque @startuml...@enduml.
    
    Retorna: lista de (nombre_diagrama, texto_completo)
    """
    with open(puml_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    diagrams = []
    pattern = re.compile(
        r'@startuml\s+(\S+)\s*\n(.*?)@enduml',
        re.DOTALL
    )
    
    for match in pattern.finditer(content):
        name = match.group(1).strip()
        body = match.group(0)  # Incluye @startuml ... @enduml
        diagrams.append((name, body))
    
    return diagrams


# ─── DESCARGA DE CADA DIAGRAMA ───────────────────────────────────────────────

def download_diagram(name: str, text: str, out_dir: str) -> bool:
    """
    Codifica y descarga un diagrama como PNG desde PlantUML Server.
    
    Args:
        name: Nombre del diagrama (para el archivo)
        text: Código PlantUML completo (@startuml...@enduml)
        out_dir: Directorio de salida
    
    Returns:
        True si se descargó exitosamente, False en caso contrario
    """
    encoded = plantuml_encode(text)
    url = f"{PLANTUML_SERVER}/png/{encoded}"
    filename = os.path.join(out_dir, f"{name}.png")
    
    print(f"  → {name}.png...", end=" ", flush=True)
    
    try:
        resp = requests.get(url, timeout=60)
        resp.raise_for_status()
        
        content_type = resp.headers.get('Content-Type', '')
        if 'image' not in content_type:
            print(f"ERROR: Content-Type={content_type}")
            return False
        
        with open(filename, 'wb') as f:
            f.write(resp.content)
        
        size_kb = len(resp.content) / 1024
        print(f"OK ({size_kb:.1f} KB)")
        return True
        
    except requests.RequestException as e:
        print(f"ERROR: {e}")
        return False


# ─── MAIN ─────────────────────────────────────────────────────────────────────

def main():
    print("=" * 60)
    print(" GENERADOR DE DIAGRAMAS UML - PLANTUML ONLINE")
    print("=" * 60)
    
    # 1. Crear directorio de salida
    os.makedirs(OUT_DIR, exist_ok=True)
    print(f"\n📁 Guardando en: {OUT_DIR}")
    
    # 2. Extraer diagramas
    print(f"\n📄 Leyendo: {PUML_FILE}")
    if not os.path.exists(PUML_FILE):
        print(f"ERROR: No se encuentra {PUML_FILE}")
        sys.exit(1)
    
    diagrams = extract_diagrams(PUML_FILE)
    total = len(diagrams)
    print(f"   Diagramas encontrados: {total}")
    
    # 3. Descargar cada diagrama
    print(f"\n🌐 Conectando a: {PLANTUML_SERVER}")
    success = 0
    failed = 0
    
    for idx, (name, text) in enumerate(diagrams, 1):
        print(f"\n[{idx}/{total}] ", end="")
        
        if download_diagram(name, text, OUT_DIR):
            success += 1
        else:
            failed += 1
        
        # Pausa para no saturar el servidor
        if idx < total:
            time.sleep(DELAY_SECONDS)
    
    # 4. Resumen
    print(f"\n{'=' * 60}")
    print(f" RESUMEN:")
    print(f"   ✅ Exitosos: {success}")
    print(f"   ❌ Fallidos: {failed}")
    print(f"   📁 Directorio: {OUT_DIR}")
    
    # Listar archivos generados
    if success > 0:
        print(f"\n📋 Archivos generados:")
        for f in sorted(os.listdir(OUT_DIR)):
            if f.endswith('.png'):
                size = os.path.getsize(os.path.join(OUT_DIR, f)) / 1024
                print(f"   {f}  ({size:.1f} KB)")
    
    print(f"\n{'=' * 60}")
    
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()