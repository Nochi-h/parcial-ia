# ============================================================
# MÉTODOS Y ATRIBUTOS
# Fuente: https://python.datalumina.com/advanced/classes/methods-attributes
# ============================================================

# Los atributos almacenan datos.
# Los métodos agregan comportamiento (funciones que pertenecen a la clase).


# --- Atributos: almacenar datos ---

# Atributos de INSTANCIA → únicos para cada objeto
class ClienteAPI:
    def __init__(self, api_key, url_base):
        self.api_key = api_key          # Cada cliente tiene su propia clave
        self.url_base = url_base        # Cada cliente tiene su propia URL
        self.contador_solicitudes = 0   # Rastrear solicitudes por cliente

cliente1 = ClienteAPI(api_key="clave1", url_base="https://api1.com")
cliente2 = ClienteAPI(api_key="clave2", url_base="https://api2.com")


# Atributos de CLASE → compartidos por todos los objetos
class ClienteAPI:
    version = "1.0"         # Igual para todos los clientes
    max_reintentos = 3      # Igual para todos los clientes

    def __init__(self, api_key):
        self.api_key = api_key   # Único para cada cliente

print(ClienteAPI.version)   # "1.0"  (acceso desde la clase)
cliente = ClienteAPI(api_key="mi-clave")
print(cliente.version)      # "1.0"  (acceso desde la instancia también)


# --- Métodos: agregar comportamiento ---

# Los métodos siempre tienen 'self' como primer parámetro,
# pero NO lo pasas al llamarlos — Python lo hace automáticamente.

class ValidadorDatos:
    def __init__(self):
        self.errores = []

    def validar_correo(self, correo):
        if "@" not in correo:
            self.errores.append(f"Correo inválido: {correo}")
            return False
        return True

    def validar_edad(self, edad):
        if edad < 0 or edad > 150:
            self.errores.append(f"Edad inválida: {edad}")
            return False
        return True

    def obtener_errores(self):
        return self.errores


# Usar el validador
validador = ValidadorDatos()

# Nota: NO pasamos self, solo el argumento real
validador.validar_correo(correo="correo-invalido")
validador.validar_edad(edad=200)

# O con argumentos posicionales
validador.validar_correo("otro-invalido")
validador.validar_edad(150)

print(validador.obtener_errores())
# ['Correo inválido: correo-invalido', 'Edad inválida: 200', 'Correo inválido: otro-invalido']


# --- Errores comunes ---

# 1. Atributos de clase mutables compartidos (¡trampa!)
class ListaTareas:
    items = []    # ¡PELIGRO: lista de clase compartida por todos!

lista1 = ListaTareas()
lista1.items.append("Comprar leche")

lista2 = ListaTareas()
print(lista2.items)   # ['Comprar leche'] — ¡Inesperado!

# Correcto: usar atributos de instancia
class ListaTareas:
    def __init__(self):
        self.items = []   # Cada instancia tiene su propia lista

lista1 = ListaTareas()
lista1.items.append("Comprar leche")

lista2 = ListaTareas()
print(lista2.items)   # []  — Correcto


# 2. No inicializar atributos en __init__
class Contador:
    def __init__(self):
        self.cuenta = 0   # Siempre inicializar en __init__

    def incrementar(self):
        self.cuenta += 1   # Seguro: self.cuenta siempre existe

c = Contador()
c.incrementar()
c.incrementar()
print(c.cuenta)   # 2
