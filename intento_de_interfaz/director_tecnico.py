import csv
import os
from tkinter import *
from tkinter import messagebox

# Configuración del archivo
ARCHIVO_CSV = "equipos_datos.csv"

# Nueva Estructura: { ('Equipo', 'Disciplina'): [ ['Jugador1', 'No Convocado'], ['Jugador2', 'Convocado'] ] }
datos_torneo = {}

# --- FUNCIONES DE ARCHIVO ---

def cargar_datos():
    """Carga los datos desde el archivo CSV manejando excepciones de manera estructurada"""
    global datos_torneo
    datos_torneo.clear()
    
    if os.path.exists(ARCHIVO_CSV):
        try:
            with open(ARCHIVO_CSV, mode='r', encoding='utf-8') as file:
                reader = csv.reader(file)
                for fila in reader:
                    if len(fila) >= 2:
                        equipo = fila[0].strip()
                        disciplina = fila[1].strip()
                        
                        # Los jugadores vienen en pares: "Nombre|Estado"
                        lista_jugadores_estado = []
                        for item in fila[2:]:
                            if "|" in item:
                                part = item.split("|")
                                lista_jugadores_estado.append([part[0], part[1]])
                        
                        datos_torneo[(equipo, disciplina)] = lista_jugadores_estado
        except Exception as e:
            messagebox.showerror("Error de Carga", f"No se pudo leer el archivo: {e}")
    else:
        # Inicialización de prueba institucional por si el archivo no existe aún
        datos_torneo[("Delfín SC", "Fútbol")] = [["Luis Anchundia", "No Convocado"], ["Mathias Leones", "No Convocado"]]
        datos_torneo[("Manta FC", "Fútbol")] = [["Erick Zambrano", "No Convocado"], ["Jeffrey Roca", "No Convocado"]]
        datos_torneo[("Delfín SC", "Básquet")] = [["Daniela Carvajal", "No Convocado"]]
        guardar_datos()

def guardar_datos():
    """Guarda la matriz de datos en el CSV plano respetando la persistencia obligatoria"""
    try:
        with open(ARCHIVO_CSV, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            for (equipo, disciplina), jugadores in datos_torneo.items():
                # Formateamos los jugadores como 'Nombre|Estado' para guardarlos en una sola línea del CSV
                jugadores_formateados = [f"{j[0]}|{j[1]}" for j in jugadores]
                writer.writerow([equipo, disciplina] + jugadores_formateados)
    except Exception as e:
        messagebox.showerror("Error de Archivo", f"No se pudo guardar la información: {e}")

# --- LÓGICA DE GESTIÓN (DIRECTOR TÉCNICO) ---

def actualizar_lista_equipos():
    """Llena el listbox con el par Equipo - Disciplina"""
    lista_equipos.delete(0, END)
    for equipo, disciplina in datos_torneo.keys():
        lista_equipos.insert(END, f"{equipo} ({disciplina})")

def obtener_clave_seleccionada():
    """Función de ayuda para obtener la tupla (equipo, disciplina) actual"""
    seleccion = lista_equipos.curselection()
    if not seleccion:
        return None
    texto_seleccionado = lista_equipos.get(seleccion[0])
    
    # Descomponer el texto "Nombre Equipo (Disciplina)"
    partes = texto_seleccionado.split(" (")
    equipo = partes[0].strip()
    disciplina = partes[1].replace(")", "").strip()
    return (equipo, disciplina)

def mostrar_jugadores(event):
    """Muestra la plantilla y destaca quién participa en el siguiente encuentro"""
    clave = obtener_clave_seleccionada()
    if clave:
        lista_jugadores.delete(0, END)
        # Mostrar el estado de convocatoria en la interfaz de forma limpia
        for j in datos_torneo[clave]:
            nombre, estado = j[0], j[1]
            marca = " [⚽ CONVOCADO]" if estado == "Convocado" else " (En Reserva)"
            lista_jugadores.insert(END, f"{nombre}{marca}")
        lbl_equipo_actual.config(text=f"{clave[0]} - Deporte: {clave[1]}")

def añadir_jugador():
    clave = obtener_clave_seleccionada()
    if not clave:
        messagebox.showwarning("Atención", "Seleccione un equipo y su disciplina de la lista izquierda")
        return
    
    nombre_jugador = entry_nombre.get().strip().title() # .title() capitaliza nombres y apellidos correctamente
    if nombre_jugador == "":
        messagebox.showerror("Error", "Debe escribir el nombre del jugador para registrarlo")
        return

    # Evitar duplicados analizando la sublista del equipo
    existe = False
    for j in datos_torneo[clave]:
        if j[0].lower() == nombre_jugador.lower():
            existe = True
            break

    if existe:
        messagebox.showerror("Error", f"El jugador ya consta en la plantilla de {clave[0]} para {clave[1]}")
    else:
        # Por defecto entra a la plantilla base como 'No Convocado'
        datos_torneo[clave].append([nombre_jugador, "No Convocado"])
        guardar_datos()
        mostrar_jugadores(None)
        entry_nombre.delete(0, END)

def alternar_convocatoria():
    """Función Clave: Permite al DT decidir quién juega el partido y quién se queda en la banca"""
    clave = obtener_clave_seleccionada()
    sel_jugador = lista_jugadores.curselection()
    
    if not clave or not sel_jugador:
        messagebox.showwarning("Atención", "Seleccione el equipo y el jugador que desea convocar/desconvocar")
        return
    
    indice_jugador = sel_jugador[0]
    estado_actual = datos_torneo[clave][indice_jugador][1]
    
    # Alternar el estado lógico
    if estado_actual == "No Convocado":
        datos_torneo[clave][indice_jugador][1] = "Convocado"
    else:
        datos_torneo[clave][indice_jugador][1] = "No Convocado"
        
    guardar_datos()
    mostrar_jugadores(None)

def eliminar_jugador():
    clave = obtener_clave_seleccionada()
    sel_jugador = lista_jugadores.curselection()
    
    if not clave or not sel_jugador:
        messagebox.showwarning("Atención", "Seleccione el equipo y el jugador a eliminar de la plantilla")
        return
    
    indice_jugador = sel_jugador[0]
    jugador_eliminado = datos_torneo[clave][indice_jugador][0]
    
    # Eliminar de la lista interna mediante el índice
    datos_torneo[clave].pop(indice_jugador)
    guardar_datos()
    mostrar_jugadores(None)
    messagebox.showinfo("Éxito", f"Se ha retirado a {jugador_eliminado} del sistema.")

# --- INTERFAZ GRÁFICA ---

cargar_datos()

ventana = Tk()
ventana.title("ULEAM - Panel Técnico de Disciplinas e Integrantes")
ventana.geometry("800x520")
ventana.config(bg="#f4f6f9")

# Panel Izquierdo
frame_izq = Frame(ventana, bg="#ffffff", bd=1, relief=SOLID)
frame_izq.pack(side=LEFT, padx=15, pady=15, fill=Y)

Label(frame_izq, text="1. Equipos y Disciplina", font=("Arial", 11, "bold"), bg="#ffffff").pack(pady=10)
lista_equipos = Listbox(frame_izq, width=35, height=18, font=("Arial", 9), bd=0, highlightthickness=1)
lista_equipos.pack(padx=10, pady=5)
lista_equipos.bind('<<ListboxSelect>>', mostrar_jugadores)

# Panel Derecho
frame_der = Frame(ventana, bg="#ffffff", bd=1, relief=SOLID)
frame_der.pack(side=RIGHT, padx=15, pady=15, fill=BOTH, expand=True)

lbl_equipo_actual = Label(frame_der, text="Seleccione un club de la izquierda", font=("Arial", 12, "bold", "italic"), bg="#ffffff", fg="#333333")
lbl_equipo_actual.pack(pady=12)

frame_herramientas = Frame(frame_der, bg="#ffffff")
frame_herramientas.pack(pady=5)

Label(frame_herramientas, text="Inscribir Jugador:", font=("Arial", 9, "bold"), bg="#ffffff").grid(row=0, column=0, padx=5)
entry_nombre = Entry(frame_herramientas, width=25, font=("Arial", 10))
entry_nombre.grid(row=0, column=1, padx=5)

Button(frame_der, text=" Agregar a la Plantilla Global", command=añadir_jugador, bg="#2ecc71", fg="white", font=("Arial", 9, "bold"), width=32).pack(pady=4)
Button(frame_der, text=" Convocar / Enviar a Reserva para Partido", command=alternar_convocatoria, bg="#3498db", fg="white", font=("Arial", 9, "bold"), width=32).pack(pady=4)
Button(frame_der, text=" Eliminar de la Disciplina", command=eliminar_jugador, bg="#e74c3c", fg="white", font=("Arial", 9, "bold"), width=32).pack(pady=4)

Label(frame_der, text="Filtro de Estado para Próximo Encuentro:", font=("Arial", 10, "bold"), bg="#ffffff").pack(pady=10)
lista_jugadores = Listbox(frame_der, width=45, height=11, font=("Courier", 9.5), bd=0, highlightthickness=1)
lista_jugadores.pack(padx=15, pady=5)

actualizar_lista_equipos()

ventana.mainloop()