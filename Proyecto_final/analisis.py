from datos import prep_datos

datos = prep_datos()[0]
inventario = prep_datos()[1]

def producto_analisis(categoria: str, producto: str, dia: str, epoca: str):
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
        
producto_ingreso("Conos", "Cono sencillo", "lunes", "seca")

