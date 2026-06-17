from tkinter import *
from tkinter import messagebox
import os

equipos = []
jugadores = {}

#GESTION DE EQUIPOS 

def registrar_equipo():
    nombre = entry_equipo.get().strip()

    if nombre == "":
        messagebox.showerror("Error", "Ingrese un nombre")
        return

    try:
        if nombre in equipos:
            raise Exception("Equipo duplicado")

        equipos.append(nombre)
        jugadores[nombre] = []

        actualizar_lista()

        messagebox.showinfo("Éxito", "Equipo registrado")

        entry_equipo.delete(0, END)

    except Exception as e:
        messagebox.showerror("Error", str(e))


def actualizar_lista():
    lista_equipos.delete(0, END)

    for equipo in equipos:
        lista_equipos.insert(END, equipo)


# ELIMINAR EQUIPO
def eliminar_equipo():
    seleccion = lista_equipos.curselection()

    if not seleccion:
        messagebox.showerror("Error", "Seleccione un equipo")
        return

    equipo = lista_equipos.get(seleccion)

    equipos.remove(equipo)
    jugadores.pop(equipo)

    actualizar_lista()

    messagebox.showinfo("Éxito", "Equipo eliminado")


# EDITAR EQUIPO
def editar_equipo():
    seleccion = lista_equipos.curselection()

    if not seleccion:
        messagebox.showerror("Error", "Seleccione un equipo")
        return

    nuevo = entry_equipo.get().strip()

    if nuevo == "":
        messagebox.showerror("Error", "Ingrese nuevo nombre")
        return

    indice = seleccion[0]
    viejo = equipos[indice]

    equipos[indice] = nuevo

    jugadores[nuevo] = jugadores.pop(viejo)

    actualizar_lista()

    messagebox.showinfo("Éxito", "Equipo editado")



ventana = Tk()
ventana.title("Torneo Deportivo")
ventana.geometry("600x500")

Label(ventana, text="Nombre del equipo").pack()

entry_equipo = Entry(ventana)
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


lista_equipos = Listbox(ventana, width=50)
lista_equipos.pack(pady=20)

ventana.mainloop()