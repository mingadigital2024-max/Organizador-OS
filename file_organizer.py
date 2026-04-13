import os
import time
import shutil
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import psutil

# Configuración de extensiones y carpetas (Mapa Exhaustivo)
EXTENSION_MAP = {
    # Documentos
    ".pdf": "Documentos/PDFs",
    ".docx": "Documentos/Word",
    ".doc": "Documentos/Word",
    ".txt": "Documentos/Texto",
    ".xlsx": "Documentos/Excel",
    ".xls": "Documentos/Excel",
    ".csv": "Documentos/Excel",
    ".pptx": "Documentos/PowerPoint",
    ".ppt": "Documentos/PowerPoint",
    ".rtf": "Documentos/Otros_Formatos",
    ".odt": "Documentos/Otros_Formatos",
    ".pages": "Documentos/Mac_Pages",
    ".numbers": "Documentos/Mac_Numbers",
    ".key": "Documentos/Mac_Keynote",
    ".epub": "Documentos/Libros_Epub",
    ".md": "Documentos/Markdown",
    ".html": "Documentos/Web_HTML",
    ".htm": "Documentos/Web_HTML",
    ".json": "Documentos/Configuraciones",
    ".xml": "Documentos/Configuraciones",
    ".log": "Documentos/Logs",
    ".css": "Documentos/Web_CSS",
    ".js": "Documentos/Web_JS",
    ".php": "Documentos/Web_PHP",
    ".rb": "Documentos/Web_Ruby",
    ".ps1": "Documentos/Web_Powershell",
    ".vbs": "Documentos/Web_VBS",

    # Música y Audio
    ".mp3": "Musica",
    ".wav": "Musica",
    ".flac": "Musica",
    ".aac": "Musica",
    ".m4a": "Musica",
    ".ogg": "Musica",
    ".wma": "Musica",
    ".mid": "Musica/MIDI",
    ".midi": "Musica/MIDI",
    ".amr": "Musica",
    ".m3u": "Musica/Playlists",
    
    # Videos
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".mov": "Videos",
    ".avi": "Videos",
    ".wmv": "Videos",
    ".flv": "Videos",
    ".webm": "Videos",
    ".mpg": "Videos",
    ".mpeg": "Videos",
    ".3gp": "Videos",
    ".m4v": "Videos",
    
    # Imágenes y Diseño
    ".jpg": "Imagenes",
    ".jpeg": "Imagenes",
    ".png": "Imagenes",
    ".gif": "Imagenes",
    ".bmp": "Imagenes",
    ".svg": "Imagenes",
    ".webp": "Imagenes",
    ".tiff": "Imagenes",
    ".ico": "Imagenes/Iconos",
    ".psd": "Imagenes/Diseño_Photoshop",
    ".ai": "Imagenes/Diseño_Illustrator",
    ".heic": "Imagenes/iPhone_HEIC",
    ".raw": "Imagenes/RAW",
    
    # Programas, Scripts e Instaladores
    ".exe": "Programas",
    ".msi": "Programas/Instaladores_Windows",
    ".dmg": "Programas/Instaladores_Mac",
    ".pkg": "Programas/Instaladores_Mac",
    ".app": "Programas/Apps_Mac",
    ".bat": "Programas/Scripts",
    ".sh": "Programas/Scripts",
    ".py": "Programas/Scripts_Python",
    ".js": "Programas/Scripts_Web",
    ".php": "Programas/Scripts_Web",
    ".rb": "Programas/Scripts",
    ".ps1": "Programas/Scripts_Powershell",
    ".vbs": "Programas/Scripts",
    
    # Comprimidos e Imágenes de Disco
    ".zip": "Comprimidos",
    ".rar": "Comprimidos",
    ".7z": "Comprimidos",
    ".tar": "Comprimidos",
    ".gz": "Comprimidos",
    ".iso": "Comprimidos/Imagenes_Disco",
    ".bz2": "Comprimidos",
    
    # Fuentes (Tipografías)
    ".ttf": "Otros/Fuentes",
    ".otf": "Otros/Fuentes",
    ".woff": "Otros/Fuentes",
    ".woff2": "Otros/Fuentes",
}

def organize_logic(file_path: Path):
    """Función principal que decide si mover un archivo y a dónde."""
    # Evitar procesar archivos ocultos, temporales o el script mismo
    if file_path.name.startswith(".") or file_path.suffix == ".tmp" or file_path.name in ["file_organizer.py", "file_organizer.pyw"]:
        return

    extension = file_path.suffix.lower()
    if extension in EXTENSION_MAP:
        category_path = EXTENSION_MAP[extension]
        # Destino es una subcarpeta dentro del directorio actual del archivo
        dest_folder = file_path.parent / category_path
        dest_folder.mkdir(parents=True, exist_ok=True)
        
        dest_path = dest_folder / file_path.name
        
        # Si el archivo ya existe en el destino, añadir un timestamp
        if dest_path.exists():
            dest_path = dest_folder / f"{file_path.stem}_{int(time.time())}{extension}"

        try:
            # Espera breve para asegurar que el archivo no esté bloqueado por otra app
            time.sleep(1)
            shutil.move(str(file_path), str(dest_path))
            print(f"[OK] Movido: {file_path.name} -> {category_path}")
        except PermissionError:
            print(f"[ESPERA] El archivo {file_path.name} está en uso. Se intentará luego.")
        except Exception as e:
            print(f"[ERROR] No se pudo mover {file_path.name}: {e}")

class FileOrganizerHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            organize_logic(Path(event.src_path))

    def on_moved(self, event):
        if not event.is_directory:
            organize_logic(Path(event.dest_path))

def scan_and_organize_existing(monitored_paths):
    """Escaneo inicial de todos los archivos existentes en las carpetas vigiladas."""
    print("\n--- Escaneando archivos existentes ---")
    for parent_folder in monitored_paths:
        if not parent_folder.exists():
            continue
        
        print(f"Buscando en: {parent_folder}")
        # Solo revisamos el primer nivel para no entrar en bucles de carpetas ya organizadas
        for item in parent_folder.iterdir():
            if item.is_file():
                organize_logic(item)
    print("--- Escaneo inicial completado ---\n")

def get_monitored_paths():
    home = Path.home()
    paths = [
        home / "Downloads",
        home / "Desktop",
        home / "Documents",
        home / "Music",
        home / "Pictures",
        home / "Videos",
    ]
    monitored_paths = [p for p in paths if p.exists()]
    
    return list(set(monitored_paths))

if __name__ == "__main__":
    print("==========================================")
    print("   Organizador Automático de Archivos V2")
    print("==========================================")
    
    paths_to_watch = get_monitored_paths()
    print("\nCarpetas a monitorear:")
    for p in paths_to_watch:
        print(f" - {p}")
    
    # 1. Organizar archivos que ya estaban allí
    scan_and_organize_existing(paths_to_watch)
    
    # 2. Iniciar el monitoreo en vivo para nuevos archivos
    event_handler = FileOrganizerHandler()
    observer = Observer()
    
    for path in paths_to_watch:
        try:
            observer.schedule(event_handler, str(path), recursive=False)
        except Exception as e:
            print(f"Error al iniciar monitoreo en {path}: {e}")
            
    observer.start()
    print("Escuchando cambios... (Cierra esta ventana para detener)")
    
    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        observer.stop()
    
    observer.join()
