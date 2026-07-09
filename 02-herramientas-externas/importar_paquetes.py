# ============================================================
# IMPORTAR PAQUETES
# Fuente: https://python.datalumina.com/libraries-apis/importing-modules
# ============================================================

# Los paquetes de Python agregan nueva funcionalidad a tus programas.
# Hay dos tipos:
#   - Integrados: vienen con Python (no requieren instalación)
#   - Externos: se instalan con pip


# --- Terminología ---
# Módulo:   Un archivo Python individual (como math.py) → una caja de herramientas
# Paquete:  Una carpeta con múltiples módulos          → un garaje con varias cajas
# Función:  Un bloque de código reutilizable           → una herramienta específica
# Clase:    Un plano para crear objetos                → un plano para construir herramientas


# --- Patrones de importación ---

# Patrón 1: Importar el módulo completo
import math
resultado = math.sqrt(16)   # Se usa: math.sqrt()

# Patrón 2: Importar elementos específicos
from math import sqrt, pi
resultado = sqrt(16)        # Se usa directamente: sqrt()


# --- Módulos integrados ---

import random

numero = random.randint(1, 10)
eleccion = random.choice(["manzana", "banana", "naranja"])
print(numero, eleccion)


# Módulos integrados comunes

# Fechas y horas
import datetime
hoy = datetime.date.today()
print(hoy)  # 2024-01-15

# Sistema operativo
import os
directorio_actual = os.getcwd()
print(directorio_actual)

# Datos JSON
import json
datos = {"nombre": "Alicia", "edad": 30}
cadena_json = json.dumps(datos)
print(cadena_json)


# --- Métodos de importación ---

# Importar módulo completo
import math
resultado = math.sqrt(16)

# Importar funciones específicas
from math import sqrt, pi
resultado = sqrt(16)
radio = 5
area_circulo = pi * radio ** 2

# Importar con alias
import datetime as dt
ahora = dt.datetime.now()

# Importar todo (¡evitar esto!)
# from math import *   # Puede causar conflictos de nombres


# --- Instalar paquetes externos ---

# En la terminal:
# pip install requests
# pip install requests==2.28.0
# pip install pandas numpy matplotlib

# Consejo: Siempre activa tu entorno virtual antes de instalar.
# Si ves "ModuleNotFoundError" después de instalar,
# probablemente instalaste en el entorno equivocado.


# --- Compartir tu proyecto: requirements.txt ---

# Crear el archivo (en la terminal):
# pip freeze > requirements.txt

# Instalar desde el archivo:
# pip install -r requirements.txt


# --- Usar paquetes externos ---

# Solicitudes web (requiere: pip install requests)
# import requests
# respuesta = requests.get("https://api.example.com/datos")
# datos = respuesta.json()

# Análisis de datos (requiere: pip install pandas)
# import pandas as pd
# datos = {
#     'nombre': ['Alicia', 'Bob', 'Carlos'],
#     'edad': [25, 30, 35],
#     'ciudad': ['CDMX', 'GDL', 'MTY']
# }
# df = pd.DataFrame(datos)
# print(df)


# --- Errores comunes ---

# 1. Paquete no instalado o entorno virtual no activado
# import pandas   # ModuleNotFoundError

# 2. Conflictos de nombres (¡no sobreescribir módulos!)
# import datetime
# datetime = "2024-01-01"  # ¡Ahora el módulo ya no existe!
# Mejor:
import datetime
cadena_fecha = "2024-01-01"   # Nombre diferente
