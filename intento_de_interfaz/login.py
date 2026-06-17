import csv

def cargar_usuarios():
    try:
        with open("usuarios.csv", "r", encoding='utf-8') as file:
            reader = csv.DictReader(file)
            return {row["usuario"]: {"clave": row["clave"], "rol": row["rol"]} for row in reader}
    except FileNotFoundError:
        # Si no existe, creamos usuarios por defecto
        return {
            "admin": {"clave": "1234", "rol": "administrador"},
            "dt_pro": {"clave": "5678", "rol": "tecnico"},
            "jugador1": {"clave": "0000", "rol": "jugador"}
        }

def login():
    usuarios = cargar_usuarios()
    print("--- SISTEMA DE GESTIÓN DEPORTIVA ---")
    usuario = input("Usuario: ")
    clave = input("Contraseña: ")

    if usuario in usuarios and usuarios[usuario]["clave"] == clave:
        print(f"\nBienvenido {usuario}. Rol: {usuarios[usuario]['rol']}")
        return usuarios[usuario]["rol"]
    else:
        print("Credenciales incorrectas.")
        return None