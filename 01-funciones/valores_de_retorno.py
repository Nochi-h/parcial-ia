# ============================================================
# VALORES DE RETORNO
# Fuente: https://python.datalumina.com/functions/return-values
# ============================================================

# Las funciones pueden calcular algo y devolver el resultado para usarlo en otro lugar.


# --- Print vs Return ---

# Esta función solo imprime
def sumar_imprimir(a, b):
    print(a + b)

# Esta función retorna un valor
def sumar_retornar(a, b):
    return a + b

# Ahora puedes usar el resultado
resultado = sumar_retornar(5, 3)
print(f"El resultado es {resultado}")  # El resultado es 8


# --- La sentencia return ---

def calcular_area(ancho, alto):
    area = ancho * alto
    return area

# Guardar el valor retornado
area_habitacion = calcular_area(10, 12)
print(f"Tamaño del cuarto: {area_habitacion} m²")  # 120

# Nota: Cuando Python encuentra 'return', sale inmediatamente de la función.
# El código después de 'return' no se ejecuta.


# --- Usar valores retornados ---

def doble(numero):
    return numero * 2

# Guardar en variable
resultado = doble(5)

# Usar en expresiones
total = doble(5) + doble(3)  # 10 + 6 = 16

# Pasar a otras funciones
print(doble(10))  # 20

# Usar en condiciones
if doble(7) > 10:
    print("¡Número grande!")


# --- Retornar múltiples valores ---

def obtener_min_max(numeros):
    return min(numeros), max(numeros)

# Obtener ambos valores
minimo, maximo = obtener_min_max([5, 2, 8, 1, 9])
print(f"Mín: {minimo}, Máx: {maximo}")  # Mín: 1, Máx: 9

# O como una tupla
resultado = obtener_min_max([5, 2, 8, 1, 9])
print(resultado)  # (1, 9)


# --- Return vs print: la diferencia ---

def obtener_saludo_print(nombre):
    print(f"Hola, {nombre}!")  # Solo muestra

def obtener_saludo_return(nombre):
    return f"Hola, {nombre}!"  # Devuelve el valor

# No puedes usar la versión con print
mensaje = obtener_saludo_print("Alicia")  # Imprime pero retorna None
print(mensaje)  # None

# Sí puedes usar la versión con return
mensaje = obtener_saludo_return("Alicia")  # Retorna el string
print(mensaje.upper())  # HOLA, ALICIA!

# Consejo: usa 'return' cuando necesites usar el resultado en otro lugar.
# Usa 'print' cuando solo quieras mostrar información.


# --- Funciones sin return ---

# Las funciones sin 'return' explícito devuelven None
def saludar(nombre):
    print(f"¡Hola, {nombre}!")
    # Sin sentencia return

resultado = saludar("Alicia")  # Imprime: ¡Hola, Alicia!
print(resultado)  # None


# --- Errores comunes ---

# 1. Olvidar el return
def calcular_suma_mal(items):
    total = sum(items)
    # ¡Se olvidó el return!

def calcular_suma(items):
    total = sum(items)
    return total  # Correcto

print(calcular_suma([1, 2, 3, 4]))  # 10


# 2. Código después del return (nunca se ejecuta)
def obtener_estado():
    return "Listo"
    print("Esto nunca se imprime")  # Inalcanzable


# 3. Imprimir en lugar de retornar
def multiplicar_mal(a, b):
    print(a * b)  # Imprime en lugar de retornar

def multiplicar(a, b):
    return a * b  # Correcto

resultado = multiplicar(3, 4)
total = resultado + 10
print(total)  # 22
