# ============================================================
# TRY Y EXCEPT
# Fuente: https://python.datalumina.com/advanced/error-handling/try-except
# ============================================================

# El bloque 'try' contiene el código que podría fallar.
# El bloque 'except' se ejecuta si ocurre un error.


# --- Estructura básica try-except ---

try:
    # Código que podría causar un error
    resultado = 10 / 0
except ZeroDivisionError:
    # Código que se ejecuta si hay un error
    print("No se puede dividir entre cero")


# --- Capturar errores específicos ---

try:
    edad = int(input("Ingresa tu edad: "))
    print(f"En 10 años tendrás {edad + 10}")
except ValueError:
    print("Por favor ingresa un número")


# --- Múltiples tipos de error ---

try:
    with open('numero.txt', 'r') as f:
        texto = f.read()
    numero = int(texto)
    resultado = 100 / numero
    print(f"Resultado: {resultado}")
except FileNotFoundError:
    print("No se encontró numero.txt")
except ValueError:
    print("El archivo no contiene un número válido")
except ZeroDivisionError:
    print("No se puede dividir entre cero")


# --- La cláusula else ---
# El código en 'else' solo se ejecuta si NO hubo ningún error

try:
    with open('datos.txt', 'r') as f:
        datos = f.read()
except FileNotFoundError:
    print("Archivo no encontrado")
else:
    # Solo se ejecuta si el archivo se abrió con éxito
    print(f"El archivo tiene {len(datos)} caracteres")


# --- La cláusula finally ---
# El código en 'finally' SIEMPRE se ejecuta, haya error o no

try:
    archivo = open('datos.txt', 'r')
    datos = archivo.read()
except FileNotFoundError:
    print("Archivo no encontrado")
finally:
    # Esto siempre se ejecuta — útil para limpiar recursos
    if 'archivo' in locals() and not archivo.closed:
        archivo.close()
    print("Limpieza completada")


# --- Errores comunes ---

# 1. Capturar excepciones demasiado amplias (oculta problemas)
try:
    procesar_datos = lambda: int("abc")
    procesar_datos()
except:
    pass  # ¡Silencio total! Dificulta depurar

# Mejor: capturar errores específicos
try:
    procesar_datos = lambda: int("abc")
    procesar_datos()
except ValueError:
    print("Formato de datos inválido")


# 2. Bloques except vacíos (ignora el error)
try:
    operacion = lambda: 1 / 0
    operacion()
except ZeroDivisionError:
    pass  # Mal: ignora el error sin avisar

# Mejor: al menos registrar el problema
try:
    operacion = lambda: 1 / 0
    operacion()
except ZeroDivisionError:
    print("Advertencia: se encontró un valor inválido")


# 3. No re-lanzar errores críticos
try:
    operacion_critica = lambda: 1 / 0
    operacion_critica()
except Exception as e:
    print(f"Error crítico: {e}")
    raise  # Deja que el error se propague hacia arriba


# --- Consejo ---
# No uses 'except:' sin especificar el tipo de error.
# Oculta problemas y hace la depuración mucho más difícil.
# Siempre captura tipos de error específicos cuando sea posible.
