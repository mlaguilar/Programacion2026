from datos import prep_datos
from analisis import producto_analisis

datos = prep_datos()[0]
categorias = prep_datos()[1]
productos = prep_datos()[2]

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
        
print(", ".join(f"{i}. {p}" for i, p in enumerate(categorias, 1)))

opcion = int(input("Elija una de las categorías disponibles (Elija solo el número): "))
categoria = categorias[opcion - 1]
