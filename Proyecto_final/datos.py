"""
Este archivo .py tiene como objetivo poder generaar el archivo .csv con los objetivos
semanales según la época en la que se encuentre del año. En nuestro caso se usarán solo
épocas seca y lluviosa por el país en el que vivimos, pero se podrían usar las 4 estaciones
en los países que viven las 4.

Este archivo va a generar 14 columnas, ya que son 7 días y 2 épocas .

Se tiene una cantidad base por cada día y por cada temporada, lo que hace que se use la cantidad
base por un factor según el día y por otro según la época, para lo cual usaremos la biblioteca math
para faciltar ciertos cálculos, pandas para el .csv y os para guardar en memoria del dispositivo.

IMPORTANTE:
a) Estas cantidades base y factores usados son de ejemplo. Se debe de adaptar según las necesidades
de la Heladería en cuestión.
b) Si el archivo .csv, en el que se escriben los datos, ya existe, el archivo .py va a preguntar antes
de sobreescribir por si no se quiere perder lo anterior que se haya hecho.
"""

import os
import math
import pandas as pd

ARCHIVO_DATOS = "objetivos_semanales.csv"
SEPARADOR = ";"

dias = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]
epocas = ["seca", "lluviosa"]

factores_dia = {
    "lunes": 1.0,
    "martes": 1.0,
    "miercoles": 1.0,
    "jueves": 1.1,
    "viernes": 1.3,
    "sabado": 1.6,
    "domingo": 1.5,
}

# Cuánto cambia la demanda según la temporada, por categoría.
# Las categorías que no aparezcan aquí usan factor_defecto
factor_defecto = {"seca": 1.0, "lluviosa": 1.0}
factores_epoca = {
    "Helados": {"seca": 1.3, "lluviosa": 1.0},
    "Conos": {"seca": 1.3, "lluviosa": 1.0},
    "Toppings": {"seca": 1.2, "lluviosa": 1.0},
    "Frutas y verduras": {"seca": 1.2, "lluviosa": 1.0},
    "Granizados": {"seca": 1.5, "lluviosa": 1.0},
    "Crepas": {"seca": 1.0, "lluviosa": 1.1},
}

# Unidades que se cuentan de forma entera (no se piden 2.3 conos).
# Estos objetivos se redondean hacia arriba; el resto, a 1 decimal.
unidades_ente = [
    "unidades", "botellas", "botes", "bolsas",
    "cajas", "paquetes", "latas", "manojos",
]

# Catálogo: (categoría, producto, unidad, cantidad_base)
# La cantidad base es lo que se quiere tener un día normal entre semana.
productos = [
    #Conos
    ("Conos", "Cono sencillo", "unidades", 200),
    ("Conos", "Cono azucarado", "unidades", 150),
    ("Conos", "Cono king", "unidades", 100),
    ("Conos", "Cono gigante", "unidades", 60),
    ("Conos", "Canastas", "unidades", 80),
    #Toppings
    ("Toppings", "Chocolate", "botellas", 3),
    ("Toppings", "Caramelo", "botellas", 3),
    ("Toppings", "Fresa", "botellas", 3),
    ("Toppings", "Leche condensada", "latas", 6),
    ("Toppings", "Maní", "bolsas", 4),
    ("Toppings", "Chispas de colores", "bolsas", 3),
    ("Toppings", "Chispas de chocolate", "bolsas", 3),
    ("Toppings", "Botonetas", "bolsas", 3),
    ("Toppings", "Almendras", "bolsas", 2),
    ("Toppings", "Coco", "bolsas", 2),
    ("Toppings", "Pasas", "bolsas", 2),
    ("Toppings", "Granola", "bolsas", 3),
    ("Toppings", "Maní mixto", "bolsas", 2),
    ("Toppings", "Nutella", "botes", 3),
    ("Toppings", "Chantilly", "botes", 4),
    ("Toppings", "Azúcar glas", "bolsas", 2),
    ("Toppings", "Gusanos ácidos", "bolsas", 3),
    ("Toppings", "Oreos", "paquetes", 10),
    #Helados
    ("Helados", "Ron con pasas", "litros", 10),
    ("Helados", "Ron con frutas", "litros", 10),
    ("Helados", "Chips", "litros", 12),
    ("Helados", "Oreo", "litros", 14),
    ("Helados", "Vainilla", "litros", 20),
    ("Helados", "Chocolate", "litros", 20),
    ("Helados", "Chicle", "litros", 10),
    ("Helados", "Monster", "litros", 8),
    ("Helados", "Combinado", "litros", 8),
    ("Helados", "Almendras", "litros", 8),
    ("Helados", "Napolitano", "litros", 12),
    ("Helados", "Cheesecake", "litros", 10),
    ("Helados", "Café", "litros", 10),
    ("Helados", "Fresa", "litros", 14),
    ("Helados", "Menta", "litros", 10),
    ("Helados", "Naranja piña", "litros", 8),
    #Frutas y verduras
    ("Frutas y verduras", "Papaya", "kilos", 5),
    ("Frutas y verduras", "Sandía", "kilos", 6),
    ("Frutas y verduras", "Piña", "kilos", 6),
    ("Frutas y verduras", "Guanábana", "kilos", 3),
    ("Frutas y verduras", "Cas", "kilos", 3),
    ("Frutas y verduras", "Mora", "kilos", 4),
    ("Frutas y verduras", "Melón", "kilos", 5),
    ("Frutas y verduras", "Banano", "kilos", 5),
    ("Frutas y verduras", "Fresa", "kilos", 5),
    ("Frutas y verduras", "Limón", "kilos", 4),
    ("Frutas y verduras", "Maracuyá", "kilos", 3),
    ("Frutas y verduras", "Mango batidos", "kilos", 4),
    ("Frutas y verduras", "Batidos verdes", "kilos", 3),
    ("Frutas y verduras", "Uva roja", "kilos", 2),
    ("Frutas y verduras", "Manzana", "kilos", 3),
    ("Frutas y verduras", "Kiwi", "kilos", 2),
    ("Frutas y verduras", "Arándanos", "kilos", 1),
    ("Frutas y verduras", "Limonada", "litros", 6),
    ("Frutas y verduras", "Melocotón en conserva", "latas", 4),
    ("Frutas y verduras", "Piña en conserva", "latas", 4),
    ("Frutas y verduras", "Lechuga", "unidades", 4),
    ("Frutas y verduras", "Tomate", "kilos", 3),
    ("Frutas y verduras", "Hongos", "kilos", 1.5),
    ("Frutas y verduras", "Cebolla", "kilos", 2),
    ("Frutas y verduras", "Mango verde", "kilos", 3),
    ("Frutas y verduras", "Culantro", "manojos", 4),
    ("Frutas y verduras", "Aguacate", "unidades", 6),
    ("Frutas y verduras", "Ajo", "kilos", 0.5),
    #Gelatinas y paquete
    ("Gelatinas y paquete", "Roja", "paquetes", 6),
    ("Gelatinas y paquete", "Verde", "paquetes", 6),
    ("Gelatinas y paquete", "Jalapeñas", "botes", 2),
    ("Gelatinas y paquete", "Diana", "paquetes", 4),
    ("Gelatinas y paquete", "Aceite de oliva", "botellas", 1),
    #Granizados
    ("Granizados", "Kola", "botellas", 3),
    #Crepas
    ("Crepas", "Huevos", "unidades", 60),
    ("Crepas", "Mantequilla", "kilos", 2),
    ("Crepas", "Leche", "litros", 8),
    ("Crepas", "Harina", "kilos", 5),
    ("Crepas", "Vainilla", "botellas", 1),
    ("Crepas", "Azúcar", "kilos", 5),
    ("Crepas", "Sal", "kilos", 1),
    #Aderezos
    ("Aderezos", "Aderezos albahaca y pizzero", "botellas", 2),
    ("Aderezos", "Aceite", "litros", 3),
    ("Aderezos", "Albahaca", "manojos", 3),
    ("Aderezos", "Mostaza", "botellas", 2),
    ("Aderezos", "Pimienta", "botes", 1),
    #Otros
    ("Otros", "Marshmallows", "bolsas", 4),
    ("Otros", "Barquillos", "cajas", 3),
    ("Otros", "Kiwi deshidratado", "bolsas", 2),
    ("Otros", "Leche pinito", "litros", 6),
]

objetivos_dia = []

for t in epocas:
    for d in dias:
        objetivos_dia.append(f"{t}_{d}")

def validacion_catalogo():
    """Revisa que el catálogo no posea productos repetidos ni una cantidad base no válida
El producto a revisar se compone por el pae (categoría, producto), esto se almacena en una lista"""
    par = []
    for categoria, producto, _, cantidad_base in productos:
        if cantidad_base <= 0:
            raise ValueError(f"La cantidad base de ({categoria}, {producto}) debe de ser mayor a 0")
        par.append((categoria, producto))
    
    if len(par) != len(set(par)):
        raise ValueError("Se repiten productos")
    
def calculo_de_objetivo(base, unidad, categoria, epoca, dia):
    factores_categoria = factores_epoca.get(categoria, factor_defecto)
    valor = base * factores_dia[dia] * factores_categoria[epoca]
    valor = round(valor, 3)
    
    if unidad in unidades_ente: 
        return math.ceil(valor)
    return round(valor, 1)
    
def filas():
    """Arma una lista de diccionario, uno por producto ofrecido, con todos sus 14 objetivos"""
    filas = []
    for categoria, producto, unidad, base in productos:
        fila = {"Categoría": categoria, "Producto": producto, "Unidad": unidad}
        for epoca in epocas:
            for dia in dias:
                columna = f"{epoca}_{dia}"
                fila[columna] = calculo_de_objetivo(base, unidad, categoria, epoca, dia)
        filas.append(fila)
    return filas

def confirmacion_sobreescritura(ruta):
    """Esta función lo que hace es preguntar si se desea reemplazar el archivo que se tiene por el nuevo"""
    if not os.path.exists(ruta):
        return True
    print(f"El archivo .csv ya existe en: {ruta}")
    print("Al sobrescribir, se pierde el arhivo anterior")
    respuesta = input("¿Sobrescribir? (s/n): ").strip().lower()
    return respuesta == "s"

def comprobacion(df):
    """Se imprime una comprobación de que todo salió bien"""
    print(f"\n Productos: {len(df)}")
    print(f"Columnas: {len(df.columns)}")
    print(f"Celdas vacías: {int(df.isna().sum().sum())}")
    print("\n Ejemplo: (Helados, vainilla)")
    ejemplo = df[(df["Categoría"] == "Helados") & (df["Producto"] == "Vainilla")]
    print(ejemplo.T.to_string(header=False))

def main():
    validacion_catalogo()
    carpeta = os.path.dirname(os.path.abspath(__file__))
    ruta = os.path.join(carpeta, ARCHIVO_DATOS)
    
    if not confirmacion_sobreescritura(ruta):
        print("Cancelado. No se modificó nada.")
        return
    df = pd.DataFrame(filas(), dtype=object)
    df.to_csv(ruta, index=False, sep=SEPARADOR, encoding="utf-8-sig")

    print(f"Archivo creado: {ruta}")
    comprobacion(df)
    
if __name__ == "__main__":
    main()