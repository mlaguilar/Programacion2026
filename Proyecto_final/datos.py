import pandas as pd 
from pathlib import Path

RUTA1 = Path(__file__).parent/ "objetivos_semanales.csv"
RUTA2 = Path(__file__).parent/ "inventario.csv"

def cargar_Datos(ruta):
     try: 
          datos = pd.read_csv(ruta, sep=";", encoding="utf-8-sig")
          return datos 
     except FileNotFoundError:
          print(f"No se encontró el archivo {ruta}")
          return None

def prep_datos():
     objetivos = cargar_Datos(RUTA1)
     inventario = cargar_Datos(RUTA2)
     categorias = objetivos["Categoría"].unique().tolist()
     productos = objetivos.groupby("Categoría", sort=False)["Producto"].unique().apply(list).to_dict()
     return [objetivos, inventario, categorias, productos]

