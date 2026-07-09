# ============================================================
# MANEJO DE ERRORES
# Fuente: https://python.datalumina.com/advanced/error-handling/index
# ============================================================

# Los errores suceden. Los archivos pueden no existir, las APIs pueden caerse,
# los usuarios pueden ingresar datos inválidos. El manejo de errores permite
# que tu programa gestione estos problemas con elegancia en lugar de bloquearse.


# --- ¿De dónde vienen los errores? ---

# Errores que TÚ cometes como programador:
#   - Errores de tipeo y sintaxis (VS Code muestra líneas amarillas)
#   - Errores de lógica como dividir por cero (solo aparecen al ejecutar)
#   - Usar variables antes de definirlas
#   - Llamar métodos que no existen

# Errores FUERA DE TU CONTROL:
#   - El usuario ingresa "abc" cuando necesitas un número
#   - Un archivo se elimina después de que tu programa arranca
#   - La conexión a internet cae durante una llamada a la API
#   - Un servicio externo devuelve datos inesperados


# --- Tipos de errores ---

# Errores de SINTAXIS: Python no puede entender tu código
# if x > 5     # SyntaxError: falta ':'
#     print("Número grande")

# Errores en TIEMPO DE EJECUCIÓN: ocurren cuando el código corre
# resultado = 10 / 0     # ZeroDivisionError
# print(puntuacion)      # NameError: variable no definida
# "hola" + 5             # TypeError: tipos incompatibles


# --- Por qué manejar errores ---

# Programa que se bloquea:
# with open('datos.txt', 'r') as f:
#     contenido = f.read()
# print("Listo!")   # Nunca llega aquí si falta el archivo

# Programa que maneja el error:
try:
    with open('datos.txt', 'r') as f:
        contenido = f.read()
except FileNotFoundError:
    print("No se encontró datos.txt")
    contenido = "datos predeterminados"
print("¡Listo!")    # Siempre llega aquí


# --- Resumen de tipos de error más comunes ---

# FileNotFoundError  → el archivo no existe
# ValueError         → el valor tiene formato o tipo incorrecto
# KeyError           → la clave del diccionario no existe
# IndexError         → posición de lista fuera de rango
# TypeError          → operación con tipos incompatibles
# AttributeError     → el atributo o método no existe
# ZeroDivisionError  → división entre cero
# NameError          → variable no definida

# Consulta errores_comunes.py para ver ejemplos de cada uno.
# Consulta try_except.py para aprender la sintaxis completa.
