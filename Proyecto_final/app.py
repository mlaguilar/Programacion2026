"""# Importamos las bibliotecas
import pandas as pd
from pathlib import Path

# Indicamos la ubicación del archivo CSV
RUTA = Path(__file__).parent / "objetivos_semanales.csv"

# Leemos el archivo
datos = pd.read_csv(RUTA, sep=";") 

# Mostramos los primeros registros
print("OBJETIVOS DE INVENTARIO")
print(datos.head())

# Mostramos información general
print("\nInformación del archivo:")
print(datos.info()) 

print("\nObjetivos para sábado en época lluviosa:")

print(datos[["Producto", "Unidad", "lluviosa_sabado"]])"""

import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "objetivos_semanales.csv"

datos = pd.read_csv(RUTA, sep=";")


# Mostrar los días disponibles
dias = [
    "lunes", "martes", "miercoles", "jueves",
    "viernes", "sabado", "domingo"
]

print("=== SISTEMA DE INVENTARIO ===")

print("\nDías disponibles:")
for dia in dias:
    print(dia.capitalize())

# Solicitar el día
dia = input("\nIngrese el día: ").lower().strip()

while dia not in dias:
    print("El día ingresado no es válido.")
    dia = input("Ingrese nuevamente el día: ").lower().strip()


# Solicitar la época
epocas = ["seca", "lluviosa"]

print("\nÉpocas disponibles:")
print("1. Seca")
print("2. Lluviosa")

epoca = input("Seleccione la época: ").lower().strip()

while epoca not in epocas:
    print("La época ingresada no es válida.")
    epoca = input("Ingrese seca o lluviosa: ").lower().strip()


# Buscar la columna correspondiente
columna = epoca + "_" + dia

print("\nOBJETIVOS DE INVENTARIO")
print(datos[["Producto", "Unidad", columna]])