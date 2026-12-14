import pandas as pd 
from pathlib import Path

RUTA = Path(__file__).parent/ "objetivos_semanales.csv"

def cargar_Datos(ruta):
     try: 
          datos = pd.read_csv(ruta, sep=";", encoding="utf-8-sig")
          return datos 
     except FileNotFoundError:
          print(f"No se encontró el archivo {ruta}")
          return None

def prep_datos():
     datos = cargar_Datos(RUTA)
     return datos 