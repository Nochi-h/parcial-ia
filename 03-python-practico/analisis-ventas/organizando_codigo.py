# ============================================================
# ORGANIZANDO EL CÓDIGO
# Fuente: https://python.datalumina.com/practical-python/organizing-code
# ============================================================

# A medida que tus scripts crecen, se vuelven más difíciles de leer y mantener.
# La solución: divide tu código en funciones y archivos separados.
#
# Ventajas:
#   - Reutilizable → escribe una vez, usa muchas veces
#   - Legible      → el script principal se mantiene simple y claro
#   - Testeable    → fácil de probar funciones individuales


# --- Ejemplo de cómo usar las funciones auxiliares ---

# En el archivo auxiliares.py tenemos:
#
#   def calcular_total(cantidad, precio):
#       """Calcula el total para un artículo individual."""
#       return cantidad * precio
#
#   def formatear_moneda(monto):
#       """Formatea un número como moneda."""
#       return f"${monto:,.2f}"
#
# Para usarlas en este archivo:

from auxiliares import calcular_total, formatear_moneda

# Ahora podemos usarlas directamente
total = calcular_total(3, 79.99)
print(formatear_moneda(total))  # $239.97


# --- Cómo funcionan las importaciones ---

# Cuando escribes: from auxiliares import calcular_total
#   1. Python busca 'auxiliares.py' en la misma carpeta
#   2. Ejecuta ese archivo y hace disponibles sus funciones
#   3. Puedes usar calcular_total() directamente

# Nota: el archivo debe estar en la misma carpeta para que
# esta importación simple funcione.


# --- Lo que has construido ---

# Empezaste con un solo archivo Python y ahora tienes:
#   ✅ Estructura de proyecto organizada
#   ✅ Comprensión de cómo Python encuentra archivos
#   ✅ Código que lee datos reales y guarda resultados
#   ✅ Funciones reutilizables en archivos separados
#
# Así es como funcionan los proyectos reales de Python.
