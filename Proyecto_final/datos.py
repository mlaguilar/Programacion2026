import pandas as pd 
from pathlib import Path

RUTA = Path(__file__).parent/ "objetivos_semanales"

def cargar_Datos(ruta):
     try: 
          datos = pd.read_csv(ruta)
          return datos 
     except FileNotFoundError:
          print(f"No se encontró el archivo {ruta}")
          return None

