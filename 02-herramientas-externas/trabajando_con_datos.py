# ============================================================
# TRABAJANDO CON DATOS
# Fuente: https://python.datalumina.com/libraries-apis/working-with-data
# ============================================================

# Tomamos la API de clima y creamos algo útil:
# obtenemos datos de los últimos 7 días, los analizamos,
# los visualizamos y los guardamos.
#
# Requiere: pip install requests pandas matplotlib


import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import os


# --- Paso 1: Obtener datos de los últimos 7 días ---

hoy = datetime.now()
hace_una_semana = hoy - timedelta(days=7)

fecha_inicio = hace_una_semana.strftime("%Y-%m-%d")
fecha_fin = hoy.strftime("%Y-%m-%d")

url = (
    f"https://api.open-meteo.com/v1/forecast"
    f"?latitude=19.43&longitude=-99.13"
    f"&start_date={fecha_inicio}&end_date={fecha_fin}"
    f"&daily=temperature_2m_max,temperature_2m_min"
)

respuesta = requests.get(url)
datos = respuesta.json()
print(datos)


# --- Paso 2: Cargar en pandas ---

datos_diarios = datos['daily']

df = pd.DataFrame({
    'fecha':    datos_diarios['time'],
    'temp_max': datos_diarios['temperature_2m_max'],
    'temp_min': datos_diarios['temperature_2m_min']
})

# Convertir strings de fecha a datetime
df['fecha'] = pd.to_datetime(df['fecha'])

print(df)


# --- Paso 3: Visualizar los datos ---

plt.figure(figsize=(10, 6))
plt.plot(df['fecha'], df['temp_max'], marker='o', label='Temp. Máx')
plt.plot(df['fecha'], df['temp_min'], marker='o', label='Temp. Mín')

plt.xlabel('Fecha')
plt.ylabel('Temperatura (°C)')
plt.title('Clima CDMX - Últimos 7 días')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('grafico_clima.png')
plt.show()


# --- Paso 4: Guardar en CSV ---

if not os.path.exists('datos'):
    os.makedirs('datos')

df.to_csv('datos/clima_cdmx.csv', index=False)
print("Datos guardados en datos/clima_cdmx.csv")


# --- Ejemplo completo integrado ---

def analizar_clima_ciudad(lat, lon, nombre_ciudad):
    """Obtiene, procesa, visualiza y guarda datos climáticos de una ciudad."""

    # 1. Obtener datos
    hoy = datetime.now()
    hace_una_semana = hoy - timedelta(days=7)
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&start_date={hace_una_semana.strftime('%Y-%m-%d')}"
        f"&end_date={hoy.strftime('%Y-%m-%d')}"
        f"&daily=temperature_2m_max,temperature_2m_min"
    )
    respuesta = requests.get(url)
    datos = respuesta.json()

    # 2. Procesar con pandas
    df = pd.DataFrame({
        'fecha':    pd.to_datetime(datos['daily']['time']),
        'temp_max': datos['daily']['temperature_2m_max'],
        'temp_min': datos['daily']['temperature_2m_min']
    })
    df['temp_prom'] = (df['temp_max'] + df['temp_min']) / 2

    # 3. Crear visualización
    plt.figure(figsize=(10, 6))
    plt.plot(df['fecha'], df['temp_max'],  'r-o', label='Máx')
    plt.plot(df['fecha'], df['temp_min'],  'b-o', label='Mín')
    plt.plot(df['fecha'], df['temp_prom'], 'g--', label='Promedio')
    plt.xlabel('Fecha')
    plt.ylabel('Temperatura (°C)')
    plt.title(f'Clima {nombre_ciudad} - Última semana')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()

    # 4. Guardar todo
    os.makedirs('datos', exist_ok=True)
    plt.savefig(f'datos/clima_{nombre_ciudad.lower()}.png')
    df.to_csv(f'datos/clima_{nombre_ciudad.lower()}.csv', index=False)

    print(f"Temperatura promedio: {df['temp_prom'].mean():.1f}°C")
    print(f"Archivos guardados en la carpeta 'datos'")
    return df


# Ejecutar para CDMX
# df_resultado = analizar_clima_ciudad(19.43, -99.13, "CDMX")
