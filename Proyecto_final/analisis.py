# ============================================================
# ANÁLISIS
# Aquí van tus funciones y operaciones.
# app.py crea un botón por cada función de la lista FUNCIONES.
#
# Cada función recibe:
#   datos   -> tabla de pandas con los productos filtrados
#   columna -> objetivo elegido en pantalla, por ejemplo "seca_lunes"
#
# Y devuelve con "return" lo que quieres ver: un texto, un número
# o una tabla de pandas. La aplicación se encarga de mostrarlo.
#
# Ejemplo (para probarlo, quita los # de la función y de la lista):
#
# def total_por_categoria(datos, columna):
#     return datos.groupby(["Categoría", "Unidad"])[columna].sum()
# ============================================================

from datos import prep_datos

# Escribe aquí tus funciones
def total():
    total_categ = 5
    return total_categ
# Un renglón por botón: ("Texto del botón", nombre_de_la_funcion)
funciones = [
    ("Total por categoría", total()),
]