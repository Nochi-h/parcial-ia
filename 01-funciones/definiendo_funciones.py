# ============================================================
# DEFINIENDO FUNCIONES
# Fuente: https://python.datalumina.com/functions/defining-functions
# ============================================================

# Una función es un bloque de código con nombre que realiza una tarea específica.
# Se define una vez y se llama cuando se necesita.


# --- Tu primera función ---

def saludar():
    print("¡Hola, mundo!")
    print("¡Bienvenido a Python!")

# Llamar la función
saludar()


# --- Sintaxis de una función ---

# def nombre_funcion():
#     # El código va aquí
#     # Debe estar indentado
#     pass


# --- Nombrar funciones ---

# Buenas prácticas
def calcular_total():
    pass

def enviar_correo():
    pass

def validar_contrasena():
    pass

# Nombres incorrectos (NO hacer esto)
# def func1():       # No es descriptivo
# def Calcular():    # Debe ser minúsculas


# --- Llamar funciones múltiples veces ---

def decir_adios():
    print("¡Adiós!")
    print("¡Hasta luego!")

decir_adios()
decir_adios()
decir_adios()


# --- Funciones con lógica ---

def revisar_clima():
    temperatura = 25
    if temperatura > 30:
        print("¡Hace calor!")
    else:
        print("¡Buen clima!")

revisar_clima()


# --- Alcance de variables: Local vs Global ---

# Variables locales: solo existen dentro de la función
def calcular_precio():
    precio = 100
    impuesto = precio * 0.1
    print(f"Total: {precio + impuesto}")

calcular_precio()  # Total: 110.0
# print(precio)  # Error: 'precio' no existe fuera de la función


# Variables globales: accesibles desde cualquier lugar
tasa_descuento = 0.15  # Variable global

def aplicar_descuento(precio):
    descuento = precio * tasa_descuento  # Lee la variable global
    return precio - descuento

resultado = aplicar_descuento(100)
print(resultado)  # 85.0


# Modificar variables globales con 'global'
contador = 0

def incrementar():
    global contador  # Declaramos que queremos modificar la variable global
    contador += 1

incrementar()
incrementar()
print(contador)  # 2


# --- Buena práctica: usar parámetros y retorno en lugar de global ---

# Mal - usa variable global
total = 0

def agregar_al_total(cantidad):
    global total
    total += cantidad

# Bien - usa parámetros y retorno
def sumar_cantidades(total_actual, cantidad):
    return total_actual + cantidad

total = 0
total = sumar_cantidades(total, 10)
total = sumar_cantidades(total, 20)
print(total)  # 30


# --- Errores comunes ---

# 1. Olvidar los paréntesis al llamar la función
# saludar   # Incorrecto - no llama la función
# saludar() # Correcto

# 2. Olvidar los dos puntos ':'
# def saludar()      # Incorrecto
# def saludar():     # Correcto

# 3. Mala indentación
# def saludar():
# print("Hola")      # Incorrecto - sin indentación
#
# def saludar():
#     print("Hola")  # Correcto
