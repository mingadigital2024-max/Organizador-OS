import subprocess
import sys
import os
from pathlib import Path

def build_executable():
    # Detectar la ruta de python
    python_exe = sys.executable
    script_name = "file_organizer.py"
    
    if not Path(script_name).exists():
        print(f"Error: {script_name} no encontrado.")
        return

    print(f"Iniciando compilación de {script_name}...")
    
    # Comando para PyInstaller
    # --onefile: Todo en un solo archivo .exe
    # --noconsole: No abre ventana de negra de comandos (ideal para apps en segundo plano)
    # --name: Nombre del ejecutable
    command = [
        python_exe, "-m", "PyInstaller",
        "--onefile",
        "--noconsole",
        "--name", "OrganizadorArchivos",
        script_name
    ]

    try:
        subprocess.run(command, check=True)
        print("\n¡Compilación exitosa!")
        print("Encontrarás el ejecutable en la carpeta 'dist/'.")
    except subprocess.CalledProcessError as e:
        print(f"\nError durante la compilación: {e}")

if __name__ == "__main__":
    build_executable()
