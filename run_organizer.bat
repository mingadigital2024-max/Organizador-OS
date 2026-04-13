@echo off
REM Lanzador del Organizador de Archivos (Windows)
REM Se ejecuta con pythonw para que no abra ventana de consola
set PYTHON_EXE=C:\Users\Surface\AppData\Local\Python\pythoncore-3.14-64\pythonw.exe
if not exist "%PYTHON_EXE%" set PYTHON_EXE=pythonw.exe

start "" "%PYTHON_EXE%" file_organizer.py
echo El organizador se está ejecutando en segundo plano.
pause
