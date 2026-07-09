# ============================================================
# HERENCIA
# Fuente: https://python.datalumina.com/advanced/classes/inheritance
# ============================================================

# La herencia es un concepto avanzado que probablemente no usarás al inicio.
# La mayoría de los programas para principiantes funcionan perfectamente sin ella.
# A medida que tus proyectos crezcan, la herencia puede limpiar mucho código repetido.
#
# Nota: no te preocupes si la herencia se siente compleja al principio.
# Primero enfócate en entender las clases básicas y regresa aquí cuando
# encuentres clases similares con funcionalidad compartida.


# --- ¿Qué es la herencia? ---

# La herencia permite crear nuevas clases basadas en clases existentes.
# La clase nueva (hija) obtiene todo de la clase padre, y puede agregar más.
#
# Ejemplo del mundo real:
#   - Todos los perros son animales (Perro hereda de Animal)
#   - Los perros tienen todo lo que tienen los animales, más cosas propias de perros


# --- Ejemplo básico de herencia ---

# Clase padre — animal general
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def comer(self):
        return f"{self.nombre} está comiendo"

    def dormir(self):
        return f"{self.nombre} está durmiendo"


# Clase hija — animal específico
class Perro(Animal):
    def ladrar(self):
        return f"{self.nombre} dice ¡guau!"


# Crear un perro
mi_perro = Perro("Buddy")
mi_perro2 = Perro(nombre="Max")

# El perro puede hacer cosas de animal (heredadas)
print(mi_perro.comer())    # Buddy está comiendo
print(mi_perro.dormir())   # Buddy está durmiendo

# El perro también puede hacer cosas de perro
print(mi_perro.ladrar())   # Buddy dice ¡guau!


# --- Agregar atributos en clases hijas ---

class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
        self.es_mascota = True

class Perro(Animal):
    def __init__(self, nombre, raza):
        super().__init__(nombre)   # Pasar nombre al __init__ del padre
        self.raza = raza           # Atributo específico de Perro

    def describir(self):
        return f"{self.nombre} es un {self.raza}"

golden = Perro("Buddy", "Golden Retriever")
poodle = Perro(nombre="Max", raza="Poodle")

print(golden.describir())   # Buddy es un Golden Retriever
print(golden.es_mascota)    # True (heredado de Animal)

# Nota: super().__init__() llama al __init__ de la clase padre.
# Esto asegura que los atributos del padre se configuren antes que los del hijo.


# --- Sobreescribir métodos ---

class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hacer_sonido(self):
        return f"{self.nombre} hace un sonido"

class Perro(Animal):
    def hacer_sonido(self):   # Sobreescribe el método del padre
        return f"{self.nombre} ladra: ¡Guau!"

class Gato(Animal):
    def hacer_sonido(self):   # Sobreescribe el método del padre
        return f"{self.nombre} maúlla: ¡Miau!"

generico = Animal(nombre="Algo")
perro    = Perro(nombre="Buddy")
gato     = Gato(nombre="Bigotes")

print(generico.hacer_sonido())   # Algo hace un sonido
print(perro.hacer_sonido())      # Buddy ladra: ¡Guau!
print(gato.hacer_sonido())       # Bigotes maúlla: ¡Miau!


# --- Caso de uso real: modelos de IA ---

class ModeloBase:
    def __init__(self, nombre_modelo):
        self.nombre_modelo = nombre_modelo
        self.cargado = False

    def cargar(self):
        print(f"Cargando {self.nombre_modelo}...")
        self.cargado = True

class ModeloTexto(ModeloBase):
    def __init__(self, nombre_modelo, longitud_max=1000):
        super().__init__(nombre_modelo)
        self.longitud_max = longitud_max

    def procesar_texto(self, texto):
        if not self.cargado:
            self.cargar()
        if len(texto) > self.longitud_max:
            texto = texto[:self.longitud_max]
        return f"Procesado: {texto}"

modelo = ModeloTexto(nombre_modelo="gpt-3.5-turbo", longitud_max=100)
resultado = modelo.procesar_texto(texto="Hola mundo")
print(resultado)


# --- ¿Cuándo usar herencia? ---

# USA herencia cuando:
#   - Existe una relación "es un" (Perro ES UN Animal)
#   - Las clases hijas comparten la mayor parte del comportamiento del padre
#   - Quieres extender funcionalidad, no reemplazarla

# NO uses herencia cuando:
#   - Las clases solo están ligeramente relacionadas
#   - Solo quieres reutilizar uno o dos métodos
#   - La relación se siente forzada


# --- Errores comunes ---

# 1. Olvidar llamar a super().__init__()
class ClaseHija(ModeloBase):
    def __init__(self, nombre_modelo):
        super().__init__(nombre_modelo)   # ¡Siempre llamar al padre primero!
        # Luego tus propios atributos...

# 2. Relación de herencia incorrecta
# Malo: Rectángulo no es un Cuadrado
# class Cuadrado:
#     def __init__(self, lado):
#         self.lado = lado
# class Rectangulo(Cuadrado):   # No tiene sentido
#     ...

# Mejor: ambos son Formas
class Forma:
    pass

class Cuadrado(Forma):
    def __init__(self, lado):
        self.lado = lado

class Rectangulo(Forma):
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
