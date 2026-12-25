from datos import prep_datos
from analisis import producto_objetivo, producto_ingreso, producto_analisis

datos = prep_datos()[0]
inventario = prep_datos()[1]
categorias = prep_datos()[2]
productos = prep_datos()[3]

dias = {"lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"}
epocas = {"seca", "lluviosa"}
while True:
    
    while True:
        dia = input("Ingrese el día de la semana a analizar: ").lower().strip()
        if dia in dias:
            break
        else:
            print("Día inválido, intente nuevamente")

    while True:
        epoca = input("Ingrese la época a analizar (Seca o Lluviosa): ").lower().strip()
        if epoca in epocas:
            break
        else:
            print("Época inválida, intente nuevamente")
            

    print("Las categorías de productos son las siguientes: ")
    print(", ".join(f"{i}. {p}" for i, p in enumerate(categorias, 1)))
    
    while True:
        try:
            opcion1 = int(input("Elija una de las categorías disponibles (Elija solo el número): "))
            if  1 <= opcion1 <= len(categorias):
                categoria = categorias[opcion1 - 1]
                break
            else: 
                print("Opción inválida. Intente nuevamente")
        except ValueError:
            print("Entrada inválida. Debe ingresar un número entero.")

    print(f"\nDentro de la categoría {categoria} están los siguientes productos: ")
    print(", ".join(f"{i}. {p}" for i, p in enumerate(productos[categoria], 1)))

    while True:
        opcion2 = input("Elija el producto que desea analizar, solo el número: ").strip()

        if opcion2.isdigit():
            opcion2 = int(opcion2)

            if 1 <= opcion2 <= len(productos[categoria]):
                producto = productos[categoria][opcion2 - 1]
                break
            else:
                print("Opción fuera de rango, intente nuevamente.")
        else:
            print("Entrada inválida. Debe ingresar un número entero.")

    cantidad, unidad = producto_objetivo(categoria, producto, dia, epoca)

    print(f"\nPara el producto {producto} el objetivo es alcanzar {cantidad} {unidad}")

    producto_ingreso(categoria, producto, dia, epoca)
    producto_analisis(categoria, producto, dia, epoca)
    
    term_ejec = int(input("Para continuar escriba 1, para terminar escriba 0: "))
    if term_ejec == 0:
        break