"""PROYECTO · PARTE 4 (GUIADA) — app.py: el menú que une todo
Este es el ÚNICO archivo que conversa con la persona: usa input, muestra resultados
y abre las ventanas de los gráficos. No hace cálculos ni filtros propios: los pide.

PASOS
  1. Importe lo necesario de datos (preparar_datos), de analisis y de graficos,
     y pyplot de matplotlib con el alias plt.

  2. Las imágenes se guardan en la carpeta del proyecto: arme cada nombre con la
     carpeta de ESTE archivo (use __file__ y .parent).

  3. Función main()
       a. Pida la tabla con preparar_datos. Si es None, termine.
       b. Repita este menú hasta que elijan 0:
            1. Resumen general
            2. Ver un periodo                   (pide año inicial y final)
            3. Años con saldo menor que un límite
            4. Año récord de nacimientos y de defunciones
            5. Mi pregunta (Promedio y varianza por entre años separados por 5 o mas años en nac y defun)                     (muestre la pregunta y su respuesta)
            6. Gráfico de tendencia             (guarda grafico.png y lo muestra)
            7. Gráfico de un periodo            (pide los años; guarda grafico_periodo.png)
            8. Barras del saldo de un periodo   (pide los años; guarda grafico_saldo.png)
            0. Salir
       c. Si escriben letras donde va un número, el programa no debe caerse:
          avise y vuelva al menú (try/except ValueError).
       d. Si la opción no existe, avise.

  4. Llame a main() dentro de  if _ _name__ == "__main__":

Ejecute:  python proyecto/app.py
Compruebe: python verificar.py app

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su código debajo de esta línea
import matplotlib.pyplot as plt
from datos import preparar_datos
from analisis import (resumen, filtrar_periodo, saldo_min, min_max_nacim_defun)
from graficos import graficar_tendencias
def main():
   df = preparar_datos()
   if df is None:
      input("NO puedo analizar, no se cargaro los datos... Enter salir")
      return
   else:
      while True:
         print("\n---- SISTEMA DE ANÁLISIS DE NACIMIENTOS Y DEFUNCIONES ----")
         print("1 - Resumen general")
         print("2 - Ver un período")
         print("3 - Años con saldo menor que un límite")
         print("4 - Año récord de nacimientos y de defunciones")
         print("5 - Mi pregunta")
         print("6 - Gráfico de tendencia")
         print("7 - Gráfico de un periodo")
         print("0 - Salir")
         opcion = input("Ingrese una opción: ")
         
         if opcion == "1":
            data = resumen(df)
            for indicador, valor in data.items():
               print(f"Indicador: {indicador} : {valor:,.0f}")
         elif opcion == "2":
            try:
               inicio = int(input("Ingrese el año inicial: "))
               fin = int(input("Ingrese el año final: "))
            except ValueError:
               print("Por favor, ingrese un número válido para los años")
               continue
            print(filtrar_periodo(df, inicio, fin))
         elif opcion == "3":
            try:
               limite = int(input("Ingrese un límite de saldo: "))
            except ValueError:
               print("Por favor, ingrese un valor válido")
            print(saldo_min(df, limite))
         elif opcion == "4":
            record_min = min_max_nacim_defun(df)[0]
            record_max = min_max_nacim_defun(df)[1]
            print("Los años con menos nacimientos o defunciones fueron\n", record_min)
            print("Los años con mas nacimientos o defunciones fueron\n", record_max)
         elif opcion == "5":
            inicio = int(input("Ingrese el primer año del análisis"))
            fin = int(input("Ingrese el segundo año del análisis (mínimo 5 años más que el anterior)"))
            if fin - inicio >= 5:
               promnacimientos = prom_varia_decada(df)[0]
               varnacimientos = prom_varia_decada(df)[1]
               promdefunciones = prom_varia_decada(df)[2]
               vardefunciones = prom_varia_decada(df)[3]
               print(f"El promedio de nacimientos entre los años {inicio} - {fin} es {promnacimientos} con varianza {varnacimientos}")
               print(f"El promedio de defunciones entre los años {inicio} - {fin} es {promdefunciones} con varianza {vardefunciones}")
            else:
               print("Ingrese dos años con diferencia mínima de 5 años")

         elif opcion == "6":
            graficar_tendencias(df)
            plt.show()
         elif opcion == "7":
            pass
         elif opcion == "0":
            input("Saliendo del programa... Presione Enter para continuar")
            break
         else:
            print("Opción no válida. Por favor, elija una opción del 0 al 7.")
if __name__ == "__main__":
   main()