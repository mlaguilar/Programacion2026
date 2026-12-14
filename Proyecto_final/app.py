# ============================================================
# CONTROL DE INVENTARIO
# Muestra cuánto hay que producir de cada producto según la
# temporada y el día de la semana.
#
# Archivos a usar:
#   datos.py: lee y prepara el CSV con los datos de los
#   productos
#   analisis.py: donde se encuentran todas las acciones a 
#   realizar
# ============================================================

import sys                        # Detecta el sistema operativo
import traceback                  # Muestra el por qué de un error
import unicodedata                # Quita tildas en una búsqueda
import tkinter as tk              # Crea ventana y objetos básicos
from tkinter import ttk           # Objetos con con estilo (tabla, listas...)
from tkinter import messagebox    # Para mensajes emergentes

from datos import prep_datos      # Para cargar los datos y los productos
from analisis import funciones    # Funciones donde se realizan las acciones para averiguar datos


# Esta parte es para la nitidez en el sistema operativo, se hace antes de abrir la ventana
# debido que esto hace parte del formato de la misma
if sys.platform == "win32":
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(1)


inventario = prep_datos()   # Tabla de pandas con los datos del CSV

# Nombres de los días a como estan en el CSV
dias = [
    "lunes", "martes", "miercoles", "jueves",
    "viernes", "sabado", "domingo"
]

# Para mostrarlos en pantalla
nombres_dias = [
    "Lunes", "Martes", "Miércoles", "Jueves",
    "Viernes", "Sábado", "Domingo"
]

#Colores a ser colocados
FONDO = "#06121B"        # Fondo de la ventana
TARJETA = "#0C1F2E"      # Fondo de los paneles y la tabla
FILA_ALTERNA = "#102738" # Una fila sí y otra no, para leer mejor
ENCABEZADO = "#0A3556"   # Barra superior 
VERDE = "#147A5C"        # Botón elegido y línea decorativa
VERDE_FILA = "#0F4035"   # Fila de cada categoría
AZUL = "#1D62AD"         # Fila seleccionada
SUAVE = "#15344C"        # Botones, campos y títulos de la tabla
HOVER = "#1E4A68"        # Color al pasar el mouse
BORDE = "#33627F"        # Bordes, para que todo se vea definido
TEXTO = "#F2F8FB"        # Texto principal
GRIS = "#AFC8D8"         # Texto secundario
BLANCO = "#FFFFFF"       # Texto sobre colores fuertes
FUENTE = "Times New Roman" # Tipo de letra

#Aquí se crea la ventana de la aplicación, su título y el color del fondo
ventana = tk.Tk()
ventana.title("Control de inventario")
ventana.configure(bg=FONDO)

# Las pantallas con zoom (125%, 150%) tienen más píxeles por pulgada, por lo que
# px() ajusta las medidas para que todo mantenga su tamaño.
escala = ventana.winfo_fpixels("1i") / 96
def px(medida):
    return round(medida * escala)


# Tamaño inicial y mínimo, sin pasarse del tamaño de la pantalla, las restas son para dejar espacios
# min es para elegir el menor tamaño posible entre la pantalla ideal y el espacio disponible en el monitor (tamaño ideal 1100 px x 780 px)
#venta.minisize es para poner un tamaño mínimo a la ventana
ancho_maximo = ventana.winfo_screenwidth() - px(40)
alto_maximo = ventana.winfo_screenheight() - px(80)
ventana.geometry(
    f"{min(px(1100), ancho_maximo)}x{min(px(700), alto_maximo)}"
)
ventana.minsize(min(px(780), ancho_maximo), min(px(560), alto_maximo))

# Estilos
estilo = ttk.Style()
estilo.theme_use("clam")   # Tema que permite cambiar los colores

# Estilo general para todos los elementos ttk, esto se sabe por el ".", ya que es como un método
estilo.configure(
    ".", background=TARJETA, foreground=TEXTO,
    bordercolor=BORDE, lightcolor=BORDE, darkcolor=BORDE
)

# Estilo para botones de día, temporada y funciones, padding es para el tamaño para los botones
# El map va a ir cambiando el botón según la acción del usuario
estilo.configure(
    "Opcion.Toolbutton",
    background=SUAVE, foreground=TEXTO, font=(FUENTE, 10),
    padding=(px(12), px(6)), borderwidth=1, relief="solid",
    anchor="center"
)
estilo.map(
    "Opcion.Toolbutton",
    background=[("selected", VERDE), ("active", HOVER)],
    foreground=[("selected", BLANCO)],
    lightcolor=[("selected", VERDE), ("active", HOVER), ("!active", SUAVE)],
    darkcolor=[("selected", VERDE), ("active", HOVER), ("!active", SUAVE)],
    relief=[("selected", "solid"), ("active", "solid")]
)

# Lista desplegable y cuadro de búsqueda
for nombre in ("TCombobox", "TEntry"):
    estilo.configure(
        nombre,
        fieldbackground=SUAVE, background=SUAVE, foreground=TEXTO,
        insertcolor=TEXTO, bordercolor=BORDE, lightcolor=SUAVE,
        darkcolor=SUAVE, arrowcolor=TEXTO, arrowsize=px(14), padding=px(6)
    )
    # Borde verde cuando se está usando
    estilo.map(
        nombre,
        bordercolor=[("focus", VERDE)],
        lightcolor=[("focus", VERDE)]
    )
estilo.map(
    "TCombobox",
    fieldbackground=[("readonly", SUAVE)],
    background=[("active", HOVER), ("readonly", SUAVE)],
    selectbackground=[("readonly", SUAVE)],
    selectforeground=[("readonly", TEXTO)]
)

# Colores de las opciones que se abren en la lista desplegable
ventana.option_add("*TCombobox*Listbox.background", SUAVE)
ventana.option_add("*TCombobox*Listbox.foreground", TEXTO)
ventana.option_add("*TCombobox*Listbox.selectBackground", VERDE)
ventana.option_add("*TCombobox*Listbox.selectForeground", BLANCO)
ventana.option_add("*TCombobox*Listbox.font", (FUENTE, 10))

# Tabla: filas, texto y color al seleccionar
estilo.layout("Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
estilo.configure(
    "Treeview",
    background=TARJETA, fieldbackground=TARJETA, foreground=TEXTO,
    rowheight=px(36), font=(FUENTE, 11), indent=px(22)
)
estilo.configure("Item", indicatorsize=px(12))   # Flecha de categoría
estilo.map(
    "Treeview",
    background=[("selected", AZUL)],
    foreground=[("selected", BLANCO)]
)

# Títulos de las columnas
estilo.configure(
    "Treeview.Heading",
    background=SUAVE, foreground=TEXTO, font=(FUENTE, 10, "bold"),
    padding=px(10), relief="flat", borderwidth=0
)
estilo.map("Treeview.Heading", background=[("active", SUAVE)])

# Barra de desplazamiento (sin flechas)
estilo.layout("Vertical.TScrollbar", [
    ("Vertical.Scrollbar.trough", {"sticky": "ns", "children": [
        ("Vertical.Scrollbar.thumb", {"expand": "1", "sticky": "nswe"})
    ]})
])
estilo.configure(
    "Vertical.TScrollbar",
    background=HOVER, troughcolor=TARJETA, bordercolor=TARJETA,
    lightcolor=HOVER, darkcolor=HOVER, arrowsize=px(12)
)
# Se oculta cuando no hay nada que desplazar
for opcion in ("background", "lightcolor", "darkcolor"):
    estilo.map("Vertical.TScrollbar", **{opcion: [("disabled", TARJETA)]})

# Variables de los filtros
temporada = tk.StringVar(value="seca")    # seca o lluviosa
dia = tk.StringVar(value="Lunes")         # día elegido
categoria = tk.StringVar(value="Todas")   # categoría elegida
busqueda = tk.StringVar()                 # texto del buscador

# Encabezado
encabezado = tk.Frame(ventana, bg=ENCABEZADO, padx=px(24), pady=px(14))
encabezado.pack(fill="x")

# Línea verde debajo del encabezado
tk.Frame(ventana, bg=VERDE, height=px(3)).pack(fill="x")


# Número grande con su descripción, a la derecha del encabezado
def dato_resumen(numero, texto):
    caja = tk.Frame(encabezado, bg=ENCABEZADO)
    caja.pack(side="right", padx=(px(28), 0))
    tk.Label(
        caja, text=numero, font=(FUENTE, 18, "bold"),
        bg=ENCABEZADO, fg=BLANCO
    ).pack()
    tk.Label(
        caja, text=texto, font=(FUENTE, 9),
        bg=ENCABEZADO, fg=GRIS
    ).pack()


dato_resumen(inventario["Categoría"].nunique(), "categorías")
dato_resumen(len(inventario), "productos")

# Título y subtítulo
tk.Label(
    encabezado, text="Control de inventario",
    font=(FUENTE, 20, "bold"), bg=ENCABEZADO, fg=BLANCO
).pack(anchor="w")

tk.Label(
    encabezado, text="Objetivos semanales de producción",
    font=(FUENTE, 10), bg=ENCABEZADO, fg=GRIS
).pack(anchor="w")

# ---------- Panel de filtros ----------
filtros = tk.Frame(
    ventana, bg=TARJETA, padx=px(16), pady=px(12),
    highlightthickness=1, highlightbackground=BORDE
)
filtros.pack(fill="x", padx=px(24), pady=(px(16), px(12)))
filtros.grid_columnconfigure(2, weight=1)   # El buscador usa el espacio libre


# Texto pequeño que va encima de cada filtro
def etiqueta(texto, fila, columna):
    tk.Label(
        filtros, text=texto, bg=TARJETA, fg=GRIS,
        font=(FUENTE, 9, "bold")
    ).grid(row=fila, column=columna, sticky="w", pady=(0, px(4)))


# Botones de día
etiqueta("Día", 0, 0)
fila_dias = tk.Frame(filtros, bg=TARJETA)
fila_dias.grid(
    row=1, column=0, columnspan=3, sticky="ew", pady=(0, px(10))
)

for i, nombre in enumerate(nombres_dias):
    ttk.Radiobutton(
        fila_dias, text=nombre, value=nombre, variable=dia,
        style="Opcion.Toolbutton", cursor="hand2"
    ).grid(row=0, column=i, sticky="ew", padx=(0, px(4)))
    # Todos los botones con el mismo ancho
    fila_dias.grid_columnconfigure(i, weight=1, uniform="dia")

# Botones de temporada
etiqueta("Temporada", 2, 0)
fila_temporada = tk.Frame(filtros, bg=TARJETA)
fila_temporada.grid(row=3, column=0, sticky="w", padx=(0, px(20)))

for valor in ("seca", "lluviosa"):
    ttk.Radiobutton(
        fila_temporada, text=valor.capitalize(), value=valor,
        variable=temporada, style="Opcion.Toolbutton", cursor="hand2"
    ).pack(side="left", padx=(0, px(4)))

# Lista de categorías
etiqueta("Categoría", 2, 1)
categorias = ["Todas"] + sorted(inventario["Categoría"].unique().tolist())
ttk.Combobox(
    filtros, textvariable=categoria, values=categorias,
    state="readonly", width=22, font=(FUENTE, 10)
).grid(row=3, column=1, sticky="w", padx=(0, px(20)))

# Buscador
etiqueta("Buscar producto", 2, 2)
ttk.Entry(
    filtros, textvariable=busqueda, font=(FUENTE, 10)
).grid(row=3, column=2, sticky="ew")

# ---------- Barra de funciones (abajo) ----------
# Se coloca antes que la tabla para que nunca quede escondida
barra_funciones = tk.Frame(
    ventana, bg=TARJETA, padx=px(16), pady=px(8),
    highlightthickness=1, highlightbackground=BORDE
)
barra_funciones.pack(
    side="bottom", fill="x", padx=px(24), pady=(0, px(16))
)

tk.Label(
    barra_funciones, text="Funciones", bg=TARJETA, fg=GRIS,
    font=(FUENTE, 9, "bold")
).pack(side="left", padx=(0, px(12)))

# ---------- Tabla ----------
marco_tabla = tk.Frame(
    ventana, bg=TARJETA,
    highlightthickness=1, highlightbackground=BORDE
)
marco_tabla.pack(fill="both", expand=True, padx=px(24), pady=(0, px(12)))
marco_tabla.grid_rowconfigure(0, weight=1)
marco_tabla.grid_columnconfigure(0, weight=1)

# "tree headings" permite mostrar categorías con productos adentro
tabla = ttk.Treeview(marco_tabla, columns=("objetivo",), show="tree headings")
tabla.heading("#0", text="Categoría / Producto", anchor="w")
tabla.heading("objetivo", text="Objetivo", anchor="w")
tabla.column("#0", width=px(480), minwidth=px(250))
tabla.column("objetivo", width=px(240), minwidth=px(150))

# Conectar la barra de desplazamiento con la tabla
scroll_y = ttk.Scrollbar(marco_tabla, orient="vertical", command=tabla.yview)
tabla.configure(yscrollcommand=scroll_y.set)

tabla.grid(row=0, column=0, sticky="nsew")
scroll_y.grid(row=0, column=1, sticky="ns")

# Colores según el tipo de fila
tabla.tag_configure(
    "categoria", background=VERDE_FILA, font=(FUENTE, 11, "bold")
)
tabla.tag_configure("par", background=FILA_ALTERNA)
tabla.tag_configure("impar", background=TARJETA)

# Recordar qué categorías cerró el usuario
cerradas = set()
tabla.bind("<<TreeviewOpen>>", lambda e: cerradas.discard(tabla.focus()))
tabla.bind("<<TreeviewClose>>", lambda e: cerradas.add(tabla.focus()))


# ---------- Funciones de la tabla ----------
# Pasa a minúsculas y quita tildes: "Plátano" -> "platano"
def normalizar(texto):
    descompuesto = unicodedata.normalize("NFD", str(texto).casefold())
    return "".join(c for c in descompuesto if not unicodedata.combining(c))


# Une cantidad y unidad: "260 unidades", "1 botella"
def texto_objetivo(cantidad, unidad):
    if cantidad == 1:                       # Singular
        if unidad == "unidades":
            unidad = "unidad"
        else:
            unidad = unidad.removesuffix("s")
    return f"{cantidad:g} {unidad}"


# Nombre de la columna del CSV elegida, por ejemplo "seca_lunes"
def columna_actual():
    posicion = nombres_dias.index(dia.get())
    return f"{temporada.get()}_{dias[posicion]}"


# Productos que cumplen con la categoría y la búsqueda
def filtrar():
    datos = inventario

    if categoria.get() != "Todas":
        datos = datos[datos["Categoría"] == categoria.get()]

    texto = normalizar(busqueda.get().strip())

    if texto:
        coincide = datos["Producto"].map(normalizar).str.contains(
            texto, regex=False
        )
        datos = datos[coincide]

    return datos


# Vuelve a llenar la tabla cada vez que cambia un filtro
def actualizar(*args):
    tabla.delete(*tabla.get_children())   # Vaciar la tabla

    columna = columna_actual()
    datos = filtrar()

    if datos.empty:
        tabla.insert("", "end", text="No se encontraron productos")
        return

    # Cada categoría con sus productos debajo
    for nombre, grupo in datos.groupby("Categoría", sort=False):
        # Se abre si se está buscando, filtrando o si no se cerró
        abierta = (
            bool(busqueda.get().strip())
            or categoria.get() != "Todas"
            or nombre not in cerradas
        )

        # Fila de la categoría
        tabla.insert(
            "", "end", iid=nombre,
            text=f" {nombre}  ({len(grupo)})",
            open=abierta, tags=("categoria",)
        )

        # Filas de sus productos
        for i, (_, fila) in enumerate(grupo.iterrows()):
            tabla.insert(
                nombre, "end",
                text=fila["Producto"],
                values=(texto_objetivo(fila[columna], fila["Unidad"]),),
                tags=("par" if i % 2 == 0 else "impar",)
            )


# ---------- Funciones extra ----------
# Ejecuta una función de funciones.py y avisa si tiene un error
def ejecutar_funcion(funcion):
    try:
        # .copy() evita que la función cambie los datos originales
        funcion(ventana, filtrar().copy(), columna_actual())
    except Exception as error:
        traceback.print_exc()   # Detalle en la terminal
        messagebox.showerror("Error en la función", repr(error))


# Crear un botón por cada función registrada
for texto_boton, funcion in funciones:
    ttk.Button(
        barra_funciones, text=texto_boton, style="Opcion.Toolbutton",
        cursor="hand2",
        command=lambda f=funcion: ejecutar_funcion(f)
    ).pack(side="left", padx=(0, px(6)))

if not funciones:
    tk.Label(
        barra_funciones, text="Todavía no hay funciones agregadas",
        bg=TARJETA, fg=GRIS, font=(FUENTE, 10), pady=px(6)
    ).pack(side="left")

# ---------- Inicio ----------
# Actualizar la tabla cuando cambie cualquier filtro
for variable in (temporada, dia, categoria, busqueda):
    variable.trace_add("write", actualizar)

actualizar()   # Primera carga de la tabla

# Barra de título oscura (solo Windows 10/11)
if sys.platform == "win32":
    ventana.update()
    ctypes.windll.dwmapi.DwmSetWindowAttribute(
        ctypes.windll.user32.GetParent(ventana.winfo_id()),
        20, ctypes.byref(ctypes.c_int(1)), ctypes.sizeof(ctypes.c_int)
    )

ventana.mainloop()   # Mantener la ventana abierta