from datos import prep_datos
from analisis import producto_analisis

datos = prep_datos()[0]
inventario = prep_datos()[1]
categorias = prep_datos()[2]
productos = prep_datos()[3]

dias = {"lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"}
epocas = {"seca", "lluviosa"}

while True:
    dia = input("Ingrese el día de la semana a analizar: ").lower().strip()
    if dia in dias:
        break
    else:
        print("Día inválido, intente nuevamente")

while True:
    epoca = input("Ingrese la época a analizar: ").lower().strip()
    if epoca in epocas:
        break
    else:
        print("Época inválida, intente nuevamente")
        

print("Las categorías de productos son las siguientes: ")
print(", ".join(f"{i}. {p}" for i, p in enumerate(categorias, 1)))

opcion1 = int(input("Elija una de las categorías disponibles (Elija solo el número): "))
categoria = categorias[opcion1 - 1]

print(f"Dentro de la categoría {categoria} están los siguientes productos: ")
print(", ".join(f"{i}. {p}" for i, p in enumerate(productos[categoria], 1)))

opcion2 = int(input("Elija la opción que desea analizar: "))
producto = productos[categoria][opcion2 - 1]

cantidad, unidad = producto_analisis(categoria, producto, dia, epoca)

print(f"Para el producto {producto} el objetivo es alcanzar {cantidad} {unidad}")