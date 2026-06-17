from login import login
from administrador import registrar_equipo,actualizar_lista, eliminar_equipo, editar_equipo
from director_tecnico import actualizar_lista_equipos, mostrar_jugadores, añadir_jugador, eliminar_jugador

def menu_admin():
    while True:
        print("1. Gestionar Equipos\n2. Gestionar Partidos\n3. Ver Tablas\n4. Salir")
        try:
           opcion=int(input("ingrese una opcion del menu"))

        except ValueError:
           print("Error, escoja una opcion del menu")
    
    

def menu_tecnico():
    print("1. Registrar Jugadores (CSV)\n2. Consultar Jugadores\n3. Salir")

def menu_jugador():
    print("1. Consultar Calendario\n2. Ver Tabla de Posiciones\n3. Salir")

def iniciar_programa():
    rol = login()
    if rol == "administrador":
        menu_admin()
    elif rol == "tecnico":
        menu_tecnico()
    elif rol == "jugador":
        menu_jugador()

iniciar_programa()