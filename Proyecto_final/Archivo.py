import csv

fac_seca = 1.20
fac_fria = 0.90

cant_obje = [
    ["Producto", "Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"],
    ["Conos", 25, 30, 20, 30, 40, 25, 50],
    ["Milkshake", 30, 25, 25, 30, 35, 30, 40],
    ["Waffles",  30, 25, 15, 10, 15, 20, 10],
    ["Brownies", 25, 20, 40, 15, 10, 20, 30]
]


with open("objetivos.csv", "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo)

    escritor.writerow(["Temporada"] + cant_obje[0])

    for fila in cant_obje[1:]:
        escritor.writerow(["Seca", fila[0]] +
                          [round(x * fac_seca) for x in fila[1:]])

        escritor.writerow(["Lluviosa", fila[0]] +
                          [round(x * fac_fria) for x in fila[1:]])