
from datos import prep_datos

datos = prep_datos()[0]
inventario = prep_datos()[1]

def producto_objetivo(categoria: str, producto: str, dia: str, epoca: str):
        filtro = ((datos["Categoría"] == categoria) & (datos["Producto"] == producto))
        cantidad = datos.loc[filtro, f"{epoca}_{dia}"].iloc[0]
        unidad = datos.loc[filtro, "Unidad"].iloc[0]
        return cantidad, unidad

def producto_ingreso(categoria: str, producto: str, dia: str, epoca: str):
        cantidad_actual = float(input("Ingrese la cantidad actual existente: "))
        columna = f"{epoca}_{dia}"
        filtro = ((inventario["Categoría"] == categoria) & (inventario["Producto"] == producto))
        
        if not filtro.any():
                print("Producto no encontrado.")
                return
        inventario.loc[filtro, columna] = cantidad_actual
        inventario.to_csv("inventario.csv", index=False, sep=";", encoding="utf-8-sig")

        print("Cantidad actualizada correctamente.")
        
def producto_analisis(categoria: str, producto: str, dia: str, epoca: str):
        columna = f"{epoca}_{dia}"
        filtro_inventario = ((inventario["Categoría"] == categoria) & (inventario["Producto"] == producto))
        filtro_datos = ((datos["Categoría"] == categoria) & (datos["Producto"] == producto))
        cant_existente = inventario.loc[filtro_inventario, columna].iloc[0]
        cant_objetivo = datos.loc[filtro_datos, columna].iloc[0]
        unidad = inventario.loc[filtro_inventario, "Unidad"].iloc[0]
        
        if cant_existente < cant_objetivo:
                print(f"No se cumple con el objetivo semanal, hace falta {cant_objetivo - cant_existente} {unidad} de {producto}")
        elif cant_existente == cant_objetivo:
                print(f"Se esta en el objetivo semanal de {cant_objetivo} {unidad} de {producto}")
        else:
                print(f"Se sobrepasa el objetivo semanal por {cant_existente - cant_objetivo} {unidad} de {producto}")

