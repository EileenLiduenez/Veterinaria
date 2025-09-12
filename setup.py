# setup.py
import os
import shutil
from datetime import datetime

def setup_project():
    """Script de instalación del proyecto"""
    print("🐾 CONFIGURACIÓN DEL SISTEMA VETERINARIO")
    print("=" * 50)
    
    # Crear carpetas necesarias
    folders = ['backups', 'reportes', 'logs']
    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"✅ Carpeta creada: {folder}")
        else:
            print(f"✅ Carpeta existente: {folder}")
    
    # Verificar Python
    import sys
    print(f"✅ Python version: {sys.version}")
    
    # Crear backup inicial
    try:
        from models.database import backup_db
        backup_db()
        print("✅ Backup inicial creado")
    except:
        print("⚠️  No se pudo crear backup inicial")
    
    print("\n🎉 Configuración completada!")
    print("Ejecute: python main.py")

if __name__ == "__main__":
    setup_project()