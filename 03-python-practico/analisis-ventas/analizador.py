# ============================================================
# ANALIZADOR DE VENTAS
# Fuente: https://python.datalumina.com/practical-python/organizing-code
#         https://python.datalumina.com/practical-python/working-with-files
# ============================================================

# Script principal del proyecto de análisis de ventas.
# Requiere: pip install pandas openpyxl

import pandas as pd
import json
import os
from auxiliares import calcular_total, formatear_moneda


# --- Verificar que estamos en el lugar correcto ---
print("Directorio actual:", os.getcwd())

data_path = "datos/ventas.csv"
if os.path.exists(data_path):
    print(f"✅ Encontrado {data_path}")
else:
    print(f"❌ No se encontró {data_path}")
    print("Asegúrate de ejecutar desde la carpeta analisis-ventas/")


# --- Leer el archivo CSV ---
df = pd.read_csv('datos/ventas.csv')
print("\nDatos de ventas:")
print(df)
print(f"\nDimensiones: {df.shape[0]} filas, {df.shape[1]} columnas")


# --- Calcular totales ---
totales = []
for index, fila in df.iterrows():
    total = calcular_total(fila['cantidad'], fila['precio'])
    totales.append(total)

df['total'] = totales


# --- Mostrar con totales formateados ---
print("\nVentas con totales:")
for index, fila in df.iterrows():
    total_formateado = formatear_moneda(fila['total'])
    print(f"{fila['producto']}: {total_formateado}")

gran_total = df['total'].sum()
print(f"\nTotal General: {formatear_moneda(gran_total)}")


# --- Guardar en diferentes formatos ---
os.makedirs('salida', exist_ok=True)

# JSON (bueno para APIs web)
df.to_json('salida/ventas.json', orient='records', indent=2)

# Excel (bueno para compartir)
df.to_excel('salida/ventas.xlsx', index=False)

# CSV actualizado (con la columna total)
df.to_csv('salida/ventas_con_totales.csv', index=False)

print("\nArchivos guardados:")
print("- salida/ventas.json")
print("- salida/ventas.xlsx")
print("- salida/ventas_con_totales.csv")
