from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Combobox

equipos = []
jugadores = {}
partidos = []
tabla = {}

# ------------------ GESTIÓN DE EQUIPOS ------------------

def registrar_equipo():
    nombre = entry_equipo.get().strip()

    if nombre == "":
        messagebox.showerror("Error", "Ingrese un nombre")
        return

    if nombre in equipos:
        messagebox.showerror("Error", "El equipo ya existe")
        return

    equipos.append(nombre)
    jugadores[nombre] = []
    tabla[nombre] = 0

    actualizar_lista()
    actualizar_combobox()

    entry_equipo.delete(0, END)

    messagebox.showinfo("Éxito", "Equipo registrado")


def actualizar_lista():
    lista_equipos.delete(0, END)

    for equipo in equipos:
        lista_equipos.insert(END, equipo)


def actualizar_combobox():
    combo_local["values"] = equipos
    combo_visitante["values"] = equipos


def eliminar_equipo():
    seleccion = lista_equipos.curselection()

    if not seleccion:
        messagebox.showerror("Error", "Seleccione un equipo")
        return

    indice = seleccion[0]
    equipo = equipos[indice]

    equipos.remove(equipo)
    jugadores.pop(equipo, None)
    tabla.pop(equipo, None)

    actualizar_lista()
    actualizar_combobox()
    mostrar_tabla()

    messagebox.showinfo("Éxito", "Equipo eliminado")


def editar_equipo():
    seleccion = lista_equipos.curselection()

    if not seleccion:
        messagebox.showerror("Error", "Seleccione un equipo")
        return

    nuevo = entry_equipo.get().strip()

    if nuevo == "":
        messagebox.showerror("Error", "Ingrese un nuevo nombre")
        return

    if nuevo in equipos:
        messagebox.showerror("Error", "Ese nombre ya existe")
        return

    indice = seleccion[0]
    viejo = equipos[indice]

    equipos[indice] = nuevo

    jugadores[nuevo] = jugadores.pop(viejo)
    tabla[nuevo] = tabla.pop(viejo)

    actualizar_lista()
    actualizar_combobox()
    mostrar_tabla()

    entry_equipo.delete(0, END)

    messagebox.showinfo("Éxito", "Equipo editado")


# ------------------ PARTIDOS ------------------

def guardar_partido():

    if len(equipos) < 2:
        messagebox.showerror(
            "Error",
            "Debe registrar al menos 2 equipos"
        )
        return

    equipo_local = combo_local.get()
    equipo_visitante = combo_visitante.get()

    if equipo_local == "" or equipo_visitante == "":
        messagebox.showerror(
            "Error",
            "Seleccione ambos equipos"
        )
        return

    if equipo_local == equipo_visitante:
        messagebox.showerror(
            "Error",
            "Los equipos no pueden ser iguales"
        )
        return

    try:
        goles_local = int(entry_goles_local.get())
        goles_visitante = int(entry_goles_visitante.get())

        if goles_local < 0 or goles_visitante < 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Error",
            "Ingrese goles válidos"
        )
        return

    partidos.append({
        "local": equipo_local,
        "visitante": equipo_visitante,
        "goles_local": goles_local,
        "goles_visitante": goles_visitante
    })

    recalcular_tabla()

    entry_goles_local.delete(0, END)
    entry_goles_visitante.delete(0, END)

    messagebox.showinfo(
        "Éxito",
        "Partido registrado correctamente"
    )


def recalcular_tabla():

    for equipo in tabla:
        tabla[equipo] = 0

    for partido in partidos:

        local = partido["local"]
        visitante = partido["visitante"]

        gl = partido["goles_local"]
        gv = partido["goles_visitante"]

        if gl > gv:
            tabla[local] += 3

        elif gv > gl:
            tabla[visitante] += 3

        else:
            tabla[local] += 1
            tabla[visitante] += 1

    mostrar_tabla()


def mostrar_tabla():

    lista_tabla.delete(0, END)

    clasificacion = sorted(
        tabla.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for equipo, puntos in clasificacion:
        lista_tabla.insert(
            END,
            f"{equipo} - {puntos} puntos"
        )


# ------------------ INTERFAZ ------------------

ventana = Tk()
ventana.title("Torneo Deportivo")
ventana.geometry("700x700")

Label(
    ventana,
    text="GESTIÓN DE EQUIPOS",
    font=("Arial", 12, "bold")
).pack(pady=10)

Label(ventana, text="Nombre del Equipo").pack()

entry_equipo = Entry(ventana, width=30)
entry_equipo.pack()

Button(
    ventana,
    text="Registrar Equipo",
    command=registrar_equipo
).pack(pady=5)

Button(
    ventana,
    text="Editar Equipo",
    command=editar_equipo
).pack(pady=5)

Button(
    ventana,
    text="Eliminar Equipo",
    command=eliminar_equipo
).pack(pady=5)

lista_equipos = Listbox(ventana, width=40)
lista_equipos.pack(pady=10)

Label(
    ventana,
    text="REGISTRO DE PARTIDOS",
    font=("Arial", 12, "bold")
).pack(pady=10)

Label(ventana, text="Equipo Local").pack()

combo_local = Combobox(ventana, state="readonly")
combo_local.pack()

Label(ventana, text="Equipo Visitante").pack()

combo_visitante = Combobox(ventana, state="readonly")
combo_visitante.pack()

Label(ventana, text="Goles Local").pack()

entry_goles_local = Entry(ventana)
entry_goles_local.pack()

Label(ventana, text="Goles Visitante").pack()

entry_goles_visitante = Entry(ventana)
entry_goles_visitante.pack()

Button(
    ventana,
    text="Guardar Partido",
    command=guardar_partido
).pack(pady=10)

Label(
    ventana,
    text="TABLA DE POSICIONES",
    font=("Arial", 12, "bold")
).pack()

lista_tabla = Listbox(ventana, width=40)
lista_tabla.pack(pady=10)

ventana.mainloop()