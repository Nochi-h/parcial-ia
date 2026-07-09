# ============================================================
# CUÁNDO USAR CLASES
# Fuente: https://python.datalumina.com/advanced/classes/when-to-use
# ============================================================

# Python soporta múltiples estilos de programación.
# Las clases no desbloquean nuevas funcionalidades — son solo una forma
# diferente de organizar tu código.
# Elige según lo que haga tu código más claro.


# --- Programación funcional vs orientada a objetos ---

# FUNCIONAL: usar funciones para transformar datos
def limpiar_texto(texto):
    return texto.strip().lower()

def eliminar_puntuacion(texto):
    return texto.replace(".", "").replace(",", "")

# Encadenar funciones
resultado = eliminar_puntuacion(limpiar_texto("  Hola, Mundo.  "))
print(resultado)   # "hola mundo"


# ORIENTADA A OBJETOS: usar clases para agrupar datos y comportamiento
class ProcesadorTexto:
    def __init__(self, texto):
        self.texto = texto

    def limpiar(self):
        self.texto = self.texto.strip().lower()
        return self    # Retorna self para permitir encadenamiento

    def eliminar_puntuacion(self):
        self.texto = self.texto.replace(".", "").replace(",", "")
        return self    # Retorna self para permitir encadenamiento

# Encadenar métodos en el objeto
procesador = ProcesadorTexto(texto="  Hola, Mundo.  ")
resultado = procesador.limpiar().eliminar_puntuacion().texto
print(resultado)   # "hola mundo"

# ¡Ambos producen el mismo resultado!
# Las clases no son "mejores" — solo son diferentes.


# --- ¿Cuándo usar clases? ---

# USA CLASES cuando necesitas:
#   ✅ Mantener estado entre operaciones
#   ✅ Agrupar datos y funciones relacionados
#   ✅ Crear múltiples instancias con comportamiento similar
#   ✅ Modelar objetos o conceptos del mundo real

# Ejemplo: un cliente que rastreamos a lo largo del tiempo
class Cliente:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo
        self.pedidos = []
        self.es_premium = False

    def agregar_pedido(self, pedido):
        self.pedidos.append(pedido)
        if len(self.pedidos) >= 5:
            self.es_premium = True

    def obtener_total_pedidos(self):
        return sum(p['monto'] for p in self.pedidos)

cliente = Cliente("Alicia", "alicia@ejemplo.com")
cliente.agregar_pedido({"producto": "Laptop", "monto": 999.99})
print(cliente.es_premium)          # False
print(cliente.obtener_total_pedidos())   # 999.99


# --- ¿Cuándo usar funciones? ---

# USA FUNCIONES cuando tienes:
#   ✅ Transformaciones simples (entrada → salida)
#   ✅ Operaciones sin estado
#   ✅ Cálculos únicos
#   ✅ Scripts pequeños

# Ejemplo: cálculos simples sin estado
def calcular_impuesto(precio, tasa=0.16):
    return precio * tasa

def aplicar_descuento(precio, porcentaje):
    return precio * (1 - porcentaje / 100)

print(calcular_impuesto(100))             # 16.0
print(aplicar_descuento(100, 10))         # 90.0

# Consejo: empieza con funciones.
# Son más simples y frecuentemente suficientes.
# Solo agrega clases cuando te encuentres pasando los mismos datos
# entre múltiples funciones, o cuando necesitas mantener estado.


# --- Errores comunes al usar clases ---

# 1. Sobre-ingeniería: no crear clases para operaciones simples
# Una clase con un solo método generalmente es mejor como función.

# Malo — innecesariamente complejo
class Calculadora:
    def sumar(self, a, b):
        return a + b

calc = Calculadora()
resultado = calc.sumar(3, 4)   # Excesivo para algo tan simple

# Mejor — simple y directo
def sumar(a, b):
    return a + b

resultado = sumar(3, 4)   # Mucho más claro


# 2. Clases "dios": clases que hacen demasiadas cosas
# Mantén las clases enfocadas en una sola responsabilidad.


# 3. Clases con solo métodos estáticos
# Si todos los métodos son independientes del objeto,
# probablemente quieras un módulo con funciones.
