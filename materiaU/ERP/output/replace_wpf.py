#!/usr/bin/env python3
"""
Replace WPF references with WinForms in the markdown source.
"""
import re

MD_PATH = "/home/elias/unaj/calidad/apaquarto/materiaU/ERP/output/ENTREGABLE_1_REVISADO.md"

with open(MD_PATH, "r", encoding="utf-8") as f:
    content = f.read()

replacements = [
    # Full phrase replacements first
    ("Windows Presentation Foundation (WPF)", "Windows Forms (WinForms)"),
    ("Interfaz de Usuario (WPF)", "Interfaz de Usuario (WinForms)"),
    ("Interfaz WPF", "Interfaz WinForms"),
    ("Patrón MVVM en WPF", "Patrón MVVM en WinForms"),
    ("MVVM en WPF", "MVVM en WinForms"),
    ("Navegación de Pantallas WPF", "Navegación de Pantallas WinForms"),
    ("Instancias WPF en Tiempo de Ejecución", "Instancias WinForms en Tiempo de Ejecución"),
    ("la aplicación WPF", "la aplicación WinForms"),
    ("aplicación WPF", "aplicación WinForms"),
    ("Cliente WPF", "Cliente WinForms"),
    ("interfaz de usuario en WPF", "interfaz de usuario en WinForms"),
    ("interfaz de usuario WPF", "interfaz de usuario WinForms"),
    ("Interfaz de usuario WPF", "Interfaz de usuario WinForms"),
    ("Windows Presentation Foundation", "Windows Forms"),
    # Generic WPF -> WinForms (careful with existing WinForms)
    ("(WPF)", "(WinForms)"),
    ("WPF", "WinForms"),
]

for old, new in replacements:
    # Apply only if old still exists (to avoid double-replacing)
    if old in content:
        content = content.replace(old, new)

# Fix any double-replacements that may have occurred
content = content.replace("Windows Forms (WinForms)", "Windows Forms (WinForms)")
content = content.replace("Windows Forms Forms", "Windows Forms")

with open(MD_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("[OK] All WPF references replaced with WinForms")