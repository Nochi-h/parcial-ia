# ============================================================
# AUXILIARES (helpers)
# Fuente: https://python.datalumina.com/practical-python/organizing-code
# ============================================================

# Funciones auxiliares reutilizables para el análisis de ventas.
# Se importan desde analizador.py con:
#   from auxiliares import calcular_total, formatear_moneda


def calcular_total(cantidad, precio):
    """Calcula el total para un artículo individual."""
    return cantidad * precio


def formatear_moneda(monto):
    """Formatea un número como moneda con símbolo de peso."""
    return f"${monto:,.2f}"
    # :.2f redondea a 2 decimales — perfecto para mostrar dinero
