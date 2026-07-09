# ============================================================
# PRIMERA CLASE
# Fuente: https://python.datalumina.com/advanced/classes/first-class
# ============================================================

# Trabajar con clases sigue un patrón simple:
#   1. Definir la clase    → crear el plano con la palabra clave 'class'
#   2. Agregar __init__    → configurar los datos al crear objetos
#   3. Crear instancias    → fabricar objetos reales desde la clase
#   4. Acceder a los datos → usar los atributos que definiste


# --- Estructura básica de una clase ---

# Los nombres de clase usan PascalCase (primera letra de cada palabra en mayúscula)
class Perro:
    pass   # Clase vacía


# --- Agregar un inicializador ---

# El método __init__ se ejecuta cuando creas un nuevo objeto
class Perro:
    def __init__(self, nombre, raza):
        self.nombre = nombre
        self.raza = raza

# Crear objetos con argumentos posicionales
perro1 = Perro("Buddy", "Golden Retriever")
perro2 = Perro("Max", "Beagle")

# O con argumentos con nombre (más claro)
perro3 = Perro(nombre="Charlie", raza="Poodle")

print(perro1.nombre)   # Buddy
print(perro2.raza)     # Beagle

# Nota sobre __init__: los dobles guiones bajos ("dunder") son la forma
# especial de Python de decir "este es el método de configuración".
# Siempre escríbelo exactamente así: __init__


# --- Entender 'self' ---

# 'self' hace referencia al objeto actual.
# Así es como un objeto mantiene sus propios datos.
# Siempre es el primer parámetro, pero NO lo pasas al llamar el método.

class Perro:
    def __init__(self, nombre):
        self.nombre = nombre   # self.nombre pertenece a ESTE perro específico

perro1 = Perro("Buddy")
perro2 = Perro(nombre="Max")

print(perro1.nombre)   # Buddy
print(perro2.nombre)   # Max


# --- Ejemplo del mundo real: configuración de API ---

class ConfiguracionAPI:
    def __init__(self, api_key, modelo="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.modelo = modelo
        self.max_tokens = max_tokens
        self.url_base = "https://api.openai.com/v1"

# Crear diferentes configuraciones
config_dev  = ConfiguracionAPI("sk-dev-key", max_tokens=50)
config_prod = ConfiguracionAPI(api_key="sk-prod-key", modelo="gpt-4", max_tokens=1000)

print(config_dev.modelo)        # gpt-3.5-turbo
print(config_prod.modelo)       # gpt-4
print(config_prod.max_tokens)   # 1000


# --- Clase vs instancia ---

# Clase:    el plano (como una receta)
# Instancia/Objeto: lo que creas desde la clase (como un pastel de la receta)

config1 = ConfiguracionAPI(api_key="clave1", max_tokens=50)
config2 = ConfiguracionAPI(api_key="clave2", max_tokens=200)

print(config1.max_tokens)   # 50
print(config2.max_tokens)   # 200

# Cambiar una no afecta a la otra
config1.max_tokens = 75
print(config1.max_tokens)   # 75
print(config2.max_tokens)   # 200 (sin cambios)


# --- Errores comunes ---

# 1. Olvidar 'self' en __init__
# class Perro:
#     def __init__(nombre):   # ¡Falta self!
#         nombre = nombre

# 2. No usar self para los atributos
# class Perro:
#     def __init__(self, nombre):
#         nombre = nombre   # Solo crea una variable local, ¡no un atributo!

# 3. Olvidar los paréntesis al crear una instancia
# mi_config = ConfiguracionAPI   # ¡Asigna la clase, no crea un objeto!
# mi_config = ConfiguracionAPI(api_key="clave")   # Correcto

# 4. Modificar la clase en lugar de la instancia
class Contador:
    def __init__(self):
        self.cuenta = 0   # Cada instancia tiene su propio contador

c1 = Contador()
c1.cuenta += 1
c2 = Contador()
print(c1.cuenta)   # 1
print(c2.cuenta)   # 0  (no se vio afectado)
