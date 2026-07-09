# ============================================================
# RUTAS EN PYTHON
# Fuente: https://python.datalumina.com/practical-python/python-paths
# ============================================================

# Entender las rutas es probablemente la parte más confusa al empezar con Python.
# Cometerás errores con rutas e importaciones — eso es completamente normal.
#
# MODELO MENTAL: siempre piensa en dos cosas:
#   1. ¿Dónde estoy?     → ¿En qué carpeta está mi script?
#   2. ¿A dónde quiero ir? → ¿Qué archivo o módulo necesito?
#
# Navegar:
#   Bajar a subcarpetas:  usa '/'  para archivos, '.'  para imports
#   Subir a carpeta padre: usa '../' para archivos, sys.path para imports
#   Misma carpeta:         usa solo el nombre del archivo


import os
import sys


# --- La regla simple ---

# Python tiene un "directorio de trabajo actual" — la carpeta donde está.
# Todas las rutas de archivos parten desde ahí.

print("Python está buscando archivos en:", os.getcwd())


# --- Encontrar tus archivos ---

# Si tienes esta estructura:
# mi-proyecto/
# ├── script.py
# ├── datos.txt
# └── carpeta/
#     └── otro.txt

# Desde script.py, Python puede encontrar:
# open("datos.txt")           → misma carpeta ✅
# open("carpeta/otro.txt")    → subcarpeta    ✅
# open("otro.txt")            → Error, está en una subcarpeta ❌


# --- Archivos regulares vs módulos ---

# ARCHIVOS REGULARES (CSV, TXT, JSON) → usan rutas con '/'
# with open("datos/ventas.csv", "r") as archivo:
#     contenido = archivo.read()

# MÓDULOS PYTHON (importar código) → usan puntos '.'
# import auxiliares                    # Busca auxiliares.py
# from carpeta.utils import helper     # Busca carpeta/utils.py


# --- Cómo Python encuentra módulos ---

# Python busca módulos en carpetas específicas. Puedes verlas:
print("\nPython busca módulos en:")
for ruta in sys.path:
    print(" -", ruta)

# La lista incluye:
#   1. La carpeta que contiene tu script
#   2. Carpetas de la librería estándar de Python
#   3. Paquetes instalados


# --- Agregar tus propias carpetas ---

# A veces necesitas que Python busque en lugares adicionales:
# sys.path.append("/ruta/a/mi/carpeta")
# import mi_modulo  # Ahora puede importarlo

# Ejemplo: importar desde la carpeta padre
# import sys, os
# padre = os.path.dirname(os.path.dirname(__file__))
# sys.path.append(padre)


# --- Errores comunes y cómo depurarlos ---

# Error 1: FileNotFoundError
# → El archivo no existe o la ruta es incorrecta
# Depurar:
print("\nArchivos en el directorio actual:")
print(os.listdir('.'))

# Error 2: ModuleNotFoundError
# → Python no encuentra el módulo que intentas importar
# Depurar: revisar sys.path (impreso arriba)

# Error 3: Confundir archivos con módulos
# Incorrecto: import datos/auxiliares   # SyntaxError
# Correcto:   import datos.auxiliares  # Para datos/auxiliares.py

# Error 4: Ejecutar desde la carpeta equivocada
# Siempre verifica:
print("\nEjecutando desde:", os.getcwd())

# Consejo: usa la barra diagonal '/' — funciona en Windows, Mac y Linux
# "datos/ventas.csv"  ✅  funciona en todos lados
# "datos\\ventas.csv" ❌  solo funciona en Windows
