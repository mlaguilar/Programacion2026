from datos import prep_datos

datos = prep_datos()[0]

def producto_analisis(categoria: str, producto: str, dia: str, epoca: str):
    filtro = ((datos["Categoría"] == categoria) &
            (datos["Producto"] == producto))

    resultado = datos.loc[filtro, f"{epoca}_{dia}"]
    return resultado.iloc[0]


