# ============================================================
# ERRORES COMUNES
# Fuente: https://python.datalumina.com/advanced/error-handling/common-errors
# ============================================================

# Los errores de Python más frecuentes y cómo solucionarlos.
# Entenderlos te ahorrará horas de depuración.

import os


# --- FileNotFoundError: archivo no encontrado ---

# Ocurre cuando el archivo no existe:
# with open('faltante.txt', 'r') as f:
#     contenido = f.read()

# Solución 1: verificar primero
if os.path.exists('datos.txt'):
    with open('datos.txt', 'r') as f:
        contenido = f.read()
else:
    print("Archivo no encontrado")

# Solución 2: usar try-except
try:
    with open('datos.txt', 'r') as f:
        contenido = f.read()
except FileNotFoundError:
    contenido = ""   # Valor predeterminado


# --- ValueError: valor con tipo o formato incorrecto ---

# Ocurre cuando:
# int("hola")     → no se puede convertir a número
# int("12.5")     → int() no acepta decimales

# Solución: validar la entrada del usuario
try:
    edad = int(input("Edad: "))
except ValueError:
    print("Por favor ingresa un número")

# Convertir con cuidado
cadena_decimal = "12.5"
numero = int(float(cadena_decimal))  # Primero a float, luego a int


# --- KeyError: clave de diccionario no existe ---

usuario = {"nombre": "Alicia", "edad": 25}
# print(usuario["correo"])   # KeyError: no hay clave 'correo'

# Solución 1: verificar si la clave existe
if "correo" in usuario:
    print(usuario["correo"])

# Solución 2: usar get() con valor predeterminado
correo = usuario.get("correo", "sin-correo@ejemplo.com")
print(correo)

# Solución 3: capturar el error
try:
    print(usuario["correo"])
except KeyError:
    print("Correo no encontrado")


# --- IndexError: posición de lista fuera de rango ---

numeros = [1, 2, 3]
# print(numeros[5])   # IndexError: solo hay 3 elementos

# Solución 1: verificar la longitud primero
if len(numeros) > 5:
    print(numeros[5])

# Solución 2: indexación negativa (con cuidado)
ultimo = numeros[-1] if numeros else None

# Solución 3: capturar el error
try:
    print(numeros[5])
except IndexError:
    print("La lista es demasiado corta")


# --- TypeError: operación con tipos incompatibles ---

# Ocurre cuando:
# "hola" + 5    → no se puede sumar texto y número
# len(42)       → los números no tienen longitud

# Solución: convertir tipos explícitamente
resultado = "hola" + str(5)   # "hola5"
representacion = str(42)       # "42"

# Verificar el tipo primero
valor = "texto"
if isinstance(valor, str):
    print(len(valor))


# --- AttributeError: atributo o método no existe ---

# texto = "hola"
# texto.append("!")   # AttributeError: los strings no tienen append

# Solución: usar el método correcto
texto = "hola"
texto = texto + "!"    # Los strings son inmutables

# Verificar si el atributo existe
class MiObjeto:
    def __init__(self):
        self.lista = []

obj = MiObjeto()
if hasattr(obj, 'lista'):
    obj.lista.append("item")


# --- Cómo leer los mensajes de error ---

# Python muestra un "traceback" cuando hay un error:
#
# Traceback (most recent call last):
#   File "script.py", line 5, in <module>
#     resultado = 10 / 0
# ZeroDivisionError: division by zero
#
# Léelo de abajo hacia arriba:
#   1. Tipo de error:    ZeroDivisionError
#   2. Mensaje:          division by zero
#   3. Ubicación:        script.py, línea 5
#   4. Código fallido:   resultado = 10 / 0
#
# ¡Los mensajes de error son tus amigos! Siempre léelos completos.


# --- Patrones de error comunes ---

# 1. Error por posición incorrecta (off-by-one)
items = ["a", "b", "c"]
# tercer_item = items[3]  # IndexError — las listas empiezan en 0
tercer_item = items[2]    # Correcto: "c"

# 2. Modificar una lista mientras se itera sobre ella
numeros = [1, 2, 3, 4, 5]
# for num in numeros:
#     if num % 2 == 0:
#         numeros.remove(num)  # ¡Peligroso! Cambia el tamaño durante la iteración
# Correcto: crear una nueva lista
numeros_impares = [n for n in numeros if n % 2 != 0]
print(numeros_impares)

# 3. Argumentos mutables predeterminados
# Malo: la misma lista se comparte entre todas las llamadas
# def agregar_item(item, lista=[]):
#     lista.append(item)
#     return lista

# Bueno: crear una nueva lista en cada llamada
def agregar_item(item, lista=None):
    if lista is None:
        lista = []
    lista.append(item)
    return lista

print(agregar_item("uno"))    # ['uno']
print(agregar_item("dos"))    # ['dos']  ← lista nueva, no acumulada
