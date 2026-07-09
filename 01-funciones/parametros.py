# ============================================================
# PARÁMETROS
# Fuente: https://python.datalumina.com/functions/parameters
# ============================================================

# Los parámetros permiten pasar datos a las funciones.
# En lugar de valores fijos, hacen que las funciones sean flexibles.


# --- Sin parámetros vs con parámetros ---

# Sin parámetros (inflexible)
def saludar_alicia():
    print("¡Hola, Alicia!")

# Con parámetros (flexible)
def saludar(nombre):
    print(f"¡Hola, {nombre}!")

# Ahora funciona para cualquiera
saludar("Alicia")
saludar("Bob")
saludar("Carlos")


# --- Parámetros básicos ---

def presentarse(nombre, edad):
    print(f"Mi nombre es {nombre}")
    print(f"Tengo {edad} años")

# Llamar con valores
presentarse("Alicia", 25)
presentarse("Bob", 30)

# Nota: Los valores que pasas al llamar una función se llaman "argumentos".
# Las variables en la definición se llaman "parámetros".
# Muchas personas usan estos términos de manera intercambiable.


# --- Múltiples parámetros ---

def calcular_total(precio, tasa_impuesto, descuento):
    impuesto = precio * tasa_impuesto
    precio_final = precio + impuesto - descuento
    print(f"Total: ${precio_final}")

# ¡El orden importa!
calcular_total(100, 0.08, 10)  # $98.0


# --- Valores predeterminados ---

def saludar_con_mensaje(nombre, saludo="Hola"):
    print(f"{saludo}, {nombre}!")

# Usar el valor predeterminado
saludar_con_mensaje("Alicia")          # Hola, Alicia!

# Reemplazar el valor predeterminado
saludar_con_mensaje("Bob", "Hola")     # Hola, Bob!
saludar_con_mensaje("Carlos", "Hey")   # Hey, Carlos!

# Consejo: Los parámetros con valores predeterminados van al final.
# Primero los requeridos, luego los opcionales.


# --- Argumentos con nombre (keyword arguments) ---

def crear_perfil(nombre, edad, ciudad):
    print(f"{nombre}, {edad}, de {ciudad}")

# Argumentos posicionales (el orden importa)
crear_perfil("Alicia", 25, "NYC")

# Argumentos con nombre (el orden no importa)
crear_perfil(ciudad="NYC", edad=25, nombre="Alicia")
crear_perfil(nombre="Bob", ciudad="LA", edad=30)


# --- Errores comunes ---

# 1. Número incorrecto de argumentos
def saludar_persona(nombre, edad):
    print(f"Hola {nombre}, tienes {edad} años")

# saludar_persona("Alicia")         # Error - faltan argumentos
# saludar_persona("Alicia", 25, "NYC")  # Error - demasiados argumentos
saludar_persona("Alicia", 25)       # Correcto


# 2. Valores predeterminados con objetos mutables
# Mal - no usar listas como valores predeterminados
def agregar_item_mal(item, lista=[]):
    lista.append(item)
    return lista

# Bien - usar None y crear una nueva lista
def agregar_item(item, lista=None):
    if lista is None:
        lista = []
    lista.append(item)
    return lista

print(agregar_item("manzana"))         # ['manzana']
print(agregar_item("pera"))            # ['pera']
print(agregar_item("uva", ["kiwi"]))   # ['kiwi', 'uva']
