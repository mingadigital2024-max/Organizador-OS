import os
import shutil
import zipfile
from pathlib import Path

def create_universal_bundle():
    base_dir = Path("Organizador_Portable")
    zip_name = "Organizador_Universal.zip"
    
    # 1. Crear estructura
    print("Creando estructura de carpetas...")
    if base_dir.exists():
        shutil.rmtree(base_dir)
    
    (base_dir / "Windows").mkdir(parents=True)
    (base_dir / "macOS").mkdir(parents=True)
    
    # 2. Copiar archivos de Windows
    print("Copiando archivos de Windows...")
    exe_src = Path("dist/OrganizadorArchivos.exe")
    if exe_src.exists():
        shutil.copy(exe_src, base_dir / "Windows/OrganizadorArchivos.exe")
    else:
        print("Aviso: El .exe no se encontró en dist/.")

    # 3. Copiar archivos de macOS
    print("Copiando archivos de macOS...")
    shutil.copy("file_organizer.py", base_dir / "macOS/file_organizer.py")
    shutil.copy("run_organizer.sh", base_dir / "macOS/run_organizer.sh")
    shutil.copy("requirements.txt", base_dir / "macOS/requirements.txt")
    
    # 4. Crear Instrucciones.txt
    print("Generando Instrucciones.txt...")
    instrucciones = """--- ORGANIZADOR DE ARCHIVOS UNIVERSAL ---

Este paquete te permite organizar tus archivos automáticamente en cualquier computadora.

--- PARA WINDOWS (PC) ---
1. Entra en la carpeta 'Windows'.
2. Haz DOBLE CLIC en 'OrganizadorArchivos.exe'.
3. ¡Listo! El programa comenzará a organizar tus archivos en segundo plano.

--- PARA macOS (MAC) ---
1. Entra en la carpeta 'macOS'.
2. Abre una Terminal en esa ubicación.
3. Escribe: sh run_organizer.sh
4. Esto iniciará el organizador automáticamente.

*Nota para Mac o usuarios avanzados*: Si quieres que el programa sea una aplicación nativa en tu Mac, ejecuta 'pip install pyinstaller' y luego 'python3 build_exe.py' en tu Mac.

--- CARPETAS MONITOREADAS ---
- Descargas (Downloads)
- Escritorio (Desktop)
- Documentos (Documents)
- Música (Music)
- Videos (Videos)
- Cualquier partición de disco conectada (D:, E:, etc.)

Desarrollado con Python por MingaDigital.
"""
    with open(base_dir / "Instrucciones.txt", "w", encoding="utf-8") as f:
        f.write(instrucciones)
        
    # 5. Comprimir todo en .zip
    print(f"Comprimiendo todo en {zip_name}...")
    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(base_dir):
            for file in files:
                file_path = Path(root) / file
                zipf.write(file_path, file_path.relative_to(base_dir.parent))
                
    print("\n¡Paquete Universal Creado con Éxito!")
    print(f"Archivo final: {Path(zip_name).absolute()}")

if __name__ == "__main__":
    create_universal_bundle()
