# ============================================================
# TRABAJANDO CON ARCHIVOS
# Fuente: https://python.datalumina.com/practical-python/working-with-files
# ============================================================

# En proyectos de Python para IA trabajarás constantemente con archivos de datos.
# Formatos comunes:
#   - CSV     → datos de hojas de cálculo o bases de datos
#   - JSON    → respuestas de APIs y configuraciones
#   - Excel   → archivos .xlsx para compartir con otros
#   - Texto   → texto sin formato para procesar
#
# Requiere: pip install pandas openpyxl


import pandas as pd
import json
import os


# --- Librerías por tipo de archivo ---

# CSV:   pandas (recomendado) o módulo csv (integrado)
# JSON:  módulo json (integrado) o pandas
# Excel: openpyxl o pandas
# Texto: open() integrado de Python


# --- Leer el CSV de ventas ---

df = pd.read_csv('datos/ventas.csv')
print("Datos CSV:")
print(df)
print(f"\nDimensiones: {df.shape[0]} filas, {df.shape[1]} columnas")

# Calcular total por fila
df['total'] = df['cantidad'] * df['precio']
print("\nCon totales:")
print(df)


# --- Guardar en diferentes formatos ---

os.makedirs('salida', exist_ok=True)

# 1. JSON (bueno para APIs web)
df.to_json('salida/ventas.json', orient='records', indent=2)

# 2. Excel (bueno para compartir con clientes o jefes)
df.to_excel('salida/ventas.xlsx', index=False)

# 3. CSV actualizado (con la columna total)
df.to_csv('salida/ventas_con_totales.csv', index=False)

print("\nArchivos guardados:")
print("- salida/ventas.json")
print("- salida/ventas.xlsx")
print("- salida/ventas_con_totales.csv")


# --- Cargar diferentes formatos ---

# CSV
# df = pd.read_csv('datos/archivo.csv')

# JSON
# df = pd.read_json('datos/archivo.json')
# Para JSON simple:
# with open('datos/config.json', 'r') as f:
#     datos = json.load(f)

# Excel
# df = pd.read_excel('datos/archivo.xlsx')

# Archivos de texto
# with open('datos/archivo.txt', 'r') as f:
#     texto = f.read()


# --- Comparación de formatos ---

# JSON  → clave-valor, ideal para APIs y aplicaciones web
# CSV   → filas y columnas, universal, ideal para análisis de datos
# Excel → binario con formato, fórmulas, ideal para usuarios de negocio


# --- Recursos para profundizar ---
# Documentación de Pandas:   https://pandas.pydata.org/docs/
# Módulo JSON de Python:     https://docs.python.org/3/library/json.html
# Módulo CSV de Python:      https://docs.python.org/3/library/csv.html
