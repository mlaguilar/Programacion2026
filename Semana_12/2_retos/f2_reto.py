"""FILTRO 2 · RETO — Las defunciones
Cargue el CSV en datos y cree:

  tabla_defunciones      tabla con las columnas "Año" y "Defunciones"
  total_defunciones      suma de todas las defunciones
  promedio_defunciones   promedio
  max_defunciones        valor más alto
  min_defunciones        valor más bajo

Muestre los resultados con un mensaje claro para cada uno.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r2
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA) # Aquí se lee el archivo CSV y se guarda en la variable datos

filtro = ["Año", "Defunciones"]
tabla_defunciones = datos[filtro].head()
defunciones = datos["Defunciones"]
total_defunciones = defunciones.sum()
promedio_defunciones = total_defunciones/len(defunciones)
max_defunciones = defunciones.max()
min_defunciones = defunciones.min()

print("Tabla filtrada:\n", tabla_defunciones)
print("El total de defunciones es: ", total_defunciones)
print(f"Promedio de defunciones: {promedio_defunciones:.2f}")
print("Máximo de defunciones", max_defunciones)
print("Mínimo de defunciones", min_defunciones)

