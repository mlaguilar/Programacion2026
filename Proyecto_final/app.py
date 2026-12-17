from datos import prep_datos

datos = prep_datos()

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
        
