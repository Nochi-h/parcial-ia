# ============================================================
# ESTRUCTURA DEL PROYECTO
# Fuente: https://python.datalumina.com/practical-python/project-structure
# ============================================================

# Los proyectos reales tienen múltiples archivos, carpetas y recursos.
# Una buena organización facilita entender y mantener el código.
#
# Estructura recomendada:
#
# analisis-ventas/
# ├── analizador.py          ← Script principal
# ├── auxiliares.py          ← Funciones reutilizables
# ├── datos/                 ← Archivos CSV y datos de entrada
# │   └── ventas.csv
# └── salida/                ← Archivos generados
#
# Buenas prácticas:
#   1. Mantén los datos separados  → carpeta 'datos/' para entrada
#   2. Usa nombres claros          → 'datos' para entrada, 'salida' para resultados
#   3. Estructura simple           → script principal al nivel del proyecto
#   4. Prueba a medida que avanzas → usa Shift+Enter en VS Code


import os

# --- Verificar que el archivo de datos existe ---
print("Directorio actual:", os.getcwd())

ruta_datos = "datos/ventas.csv"
if os.path.exists(ruta_datos):
    print(f"✅ Se encontró {ruta_datos}")
else:
    print(f"❌ No se encontró {ruta_datos}")
    print("Asegúrate de ejecutar desde la carpeta analisis-ventas/")


# --- Entender las rutas de archivos ---

# Cuando tu script está en la carpeta analisis-ventas/:
# "datos/ventas.csv"      → busca en la subcarpeta datos
# "salida/reporte.json"   → guarda en la subcarpeta salida

# Crear la carpeta de salida si no existe
os.makedirs('salida', exist_ok=True)
print("✅ Carpeta 'salida' lista")
