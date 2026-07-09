# ============================================================
# TRABAJANDO CON APIs
# Fuente: https://python.datalumina.com/libraries-apis/working-with-apis
# ============================================================

# Una API (Interfaz de Programación de Aplicaciones) es como un mesero en un restaurante.
# Le dices lo que quieres y te trae los datos.
#
# Con APIs puedes:
#   - Obtener datos de un CRM (Salesforce, HubSpot)
#   - Obtener información de pedidos de Shopify
#   - Enviar mensajes por Slack o correo electrónico
#   - Usar modelos de IA de OpenAI o Anthropic
#
# Requiere: pip install requests


import requests


# --- Tu primera llamada a una API ---

# Usaremos la API gratuita de clima Open-Meteo (no requiere API key)

latitud = 19.43    # Latitud de Ciudad de México
longitud = -99.13  # Longitud de Ciudad de México

url = f"https://api.open-meteo.com/v1/forecast?latitude={latitud}&longitude={longitud}&current=temperature_2m"

respuesta = requests.get(url)
datos = respuesta.json()

print(datos)


# --- Entender la respuesta ---

# La API devuelve datos en formato JSON (como un diccionario de Python):
# {
#     'latitude': 19.43,
#     'longitude': -99.13,
#     'timezone': 'GMT',
#     'current_units': {'temperature_2m': '°C'},
#     'current': {
#         'time': '2025-08-01T08:30',
#         'temperature_2m': 18.5
#     }
# }

# La temperatura está dentro de 'current', así que para obtenerla:
temperatura = datos['current']['temperature_2m']
print(f"Temperatura en CDMX: {temperatura}°C")


# --- Extraer lo que necesitas ---

def obtener_temperatura(lat, lon):
    """Obtiene la temperatura actual para unas coordenadas dadas."""
    respuesta = requests.get(
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,wind_speed_10m"
    )
    datos = respuesta.json()
    return datos['current']['temperature_2m']


# Obtener temperatura de diferentes ciudades
temp_cdmx    = obtener_temperatura(19.43, -99.13)
temp_paris   = obtener_temperatura(48.85, 2.35)
temp_tokio   = obtener_temperatura(35.68, 139.69)
temp_ny      = obtener_temperatura(40.71, -74.01)

print(f"CDMX:   {temp_cdmx}°C")
print(f"París:  {temp_paris}°C")
print(f"Tokio:  {temp_tokio}°C")
print(f"N. York:{temp_ny}°C")


# --- Cómo funciona ---

# 1. Envías una solicitud a la URL de la API con parámetros (ej. coordenadas)
# 2. La API procesa tu solicitud y encuentra los datos
# 3. Recibes datos en JSON de vuelta
# 4. Extraes las partes específicas que necesitas
#
# El patrón siempre es el mismo:
# conectar → enviar solicitud → recibir datos → usar datos
