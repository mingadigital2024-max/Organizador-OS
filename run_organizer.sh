#!/bin/bash
# Lanzador del Organizador de Archivos (macOS)
# Se ejecuta en segundo plano con nohup
echo "Iniciando el Organizador de Archivos en segundo plano..."
nohup python3 file_organizer.py > /dev/null 2>&1 &
echo "¡Hecho! El organizador se está ejecutando."
