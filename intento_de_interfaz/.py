import csv
import tkinter as tk
from tkinter import ttk, messagebox
 

RUTA_EQUIPOS   = "logica_de_programacion/equipos.csv"
RUTA_JUGADORES = "logica_de_programacion/equipos_datos.csv"
RUTA_PARTIDOS  = "logica_de_programacion/partidos.csv"
 

COLOR_FONDO    = "#1919E4"
COLOR_PANEL    = "#16213e"
COLOR_ACENTO   = "#0f3460"
COLOR_VERDE    = "#4ecca3"
COLOR_TEXTO    = "#eaeaea"
COLOR_FILA_PAR = "#1e2a45"
COLOR_FILA_IMP = "#162035"
 
 #juro que estan sentenciados donde no terminamos hasta las 00:00 del 1 de junio del 2026
 
def cargar_equipos():
    """Devuelve lista de nombres de equipos desde equipos.csv."""
    equipos = []
    try:
        with open(RUTA_EQUIPOS, "r", encoding="utf-8") as f:
            for fila in csv.reader(f):
                if fila:
                    equipos.append(fila[0].strip())
    except FileNotFoundError:
        messagebox.showerror("Error", f"Archivo no encontrado:\n{RUTA_EQUIPOS}")
    return equipos
 
 
def cargar_jugadores():
    """Devuelve dict {equipo: [jugador, ...]} desde equipos_datos.csv."""
    datos = {}
    try:
        with open(RUTA_JUGADORES, "r", encoding="utf-8") as f:
            for fila in csv.reader(f):
                if fila:
                    equipo    = fila[0].strip()
                    jugadores = [j.strip() for j in fila[1:] if j.strip()]
                    datos[equipo] = jugadores
    except FileNotFoundError:
        messagebox.showerror("Error", f"Archivo no encontrado:\n{RUTA_JUGADORES}")
    return datos
 
 
def calcular_tabla():
    """
    Lee partidos.csv y devuelve dict con estadísticas por equipo.
    Columnas esperadas: local, visitante, goles_local, goles_visitante
    """
    tabla = {}
    try:
        with open(RUTA_PARTIDOS, "r", encoding="utf-8") as f:
            lector = csv.DictReader(f)
            for partido in lector:
                try:
                    local     = partido["local"].strip()
                    visitante = partido["visitante"].strip()
                    gl        = int(partido["goles_local"])
                    gv        = int(partido["goles_visitante"])
                except (KeyError, ValueError):
                    continue  # fila malformada → la saltamos
 
                for equipo in (local, visitante):
                    if equipo not in tabla:
                        tabla[equipo] = dict(PJ=0, PG=0, PE=0, PP=0,
                                             GF=0, GC=0, PTS=0)
 
                tabla[local]["PJ"]     += 1
                tabla[visitante]["PJ"] += 1
                tabla[local]["GF"]     += gl
                tabla[local]["GC"]     += gv
                tabla[visitante]["GF"] += gv
                tabla[visitante]["GC"] += gl
 
                if gl > gv:
                    tabla[local]["PG"]     += 1
                    tabla[local]["PTS"]    += 3
                    tabla[visitante]["PP"] += 1
                elif gv > gl:
                    tabla[visitante]["PG"]  += 1
                    tabla[visitante]["PTS"] += 3
                    tabla[local]["PP"]      += 1
                else:
                    tabla[local]["PE"]      += 1
                    tabla[visitante]["PE"]  += 1
                    tabla[local]["PTS"]     += 1
                    tabla[visitante]["PTS"] += 1
 
    except FileNotFoundError:
        messagebox.showerror("Error", f"Archivo no encontrado:\n{RUTA_PARTIDOS}")
 
    return tabla
 
 

 
def _ventana_base(titulo: str, ancho: int, alto: int) -> tk.Toplevel:
    """Crea y devuelve una ventana secundaria con el tema oscuro."""
    v = tk.Toplevel()
    v.title(titulo)
    v.geometry(f"{ancho}x{alto}")
    v.configure(bg=COLOR_FONDO)
    v.resizable(True, True)
    return v
 
 
def _treeview_con_scroll(padre, columnas: tuple) -> tuple[ttk.Treeview, tk.Frame]:
    """
    Devuelve (Treeview estilizado, frame contenedor) con scrollbars.
    El frame ya está empaquetado; el Treeview NO (para que el llamador
    configure cabeceras antes de mostrarlo).
    """
    estilo = ttk.Style()
    estilo.theme_use("clam")
    estilo.configure("Custom.Treeview",
                     background=COLOR_FILA_IMP,
                     foreground=COLOR_TEXTO,
                     fieldbackground=COLOR_FILA_IMP,
                     rowheight=26,
                     font=("Consolas", 10))
    estilo.configure("Custom.Treeview.Heading",
                     background=COLOR_ACENTO,
                     foreground=COLOR_VERDE,
                     font=("Consolas", 10, "bold"),
                     relief="flat")
    estilo.map("Custom.Treeview",
               background=[("selected", COLOR_VERDE)],
               foreground=[("selected", COLOR_FONDO)])
 
    frame = tk.Frame(padre, bg=COLOR_FONDO)
    frame.pack(fill="both", expand=True, padx=10, pady=10)
 
    scroll_y = tk.Scrollbar(frame, orient="vertical")
    scroll_x = tk.Scrollbar(frame, orient="horizontal")
 
    tree = ttk.Treeview(frame, columns=columnas, show="headings",
                        style="Custom.Treeview",
                        yscrollcommand=scroll_y.set,
                        xscrollcommand=scroll_x.set)
 
    scroll_y.config(command=tree.yview)
    scroll_x.config(command=tree.xview)
 
    scroll_y.pack(side="right",  fill="y")
    scroll_x.pack(side="bottom", fill="x")
    tree.pack(fill="both", expand=True)
 
    return tree, frame
 
 
def _colorear_filas(tree: ttk.Treeview):
    """Alterna colores en las filas de un Treeview."""
    tree.tag_configure("par", background=COLOR_FILA_PAR)
    tree.tag_configure("imp", background=COLOR_FILA_IMP)
    for i, iid in enumerate(tree.get_children()):
        tree.item(iid, tags=("par" if i % 2 == 0 else "imp",))
 
 

def mostrar_equipos():
    equipos = cargar_equipos()
    if not equipos:
        return
 
    v    = _ventana_base("Equipos Registrados", 400, 350)
    cols = ("N°", "Equipo")
    tree, _ = _treeview_con_scroll(v, cols)
 
    tree.heading("N°",     text="N°",               anchor="center")
    tree.heading("Equipo", text="Nombre del Equipo", anchor="w")
    tree.column("N°",     width=50,  anchor="center")
    tree.column("Equipo", width=300, anchor="w")
 
    for i, nombre in enumerate(sorted(equipos), 1):
        tree.insert("", tk.END, values=(i, nombre))
 
    _colorear_filas(tree)
 
 
def mostrar_jugadores():
    datos = cargar_jugadores()
    if not datos:
        return
 
    v    = _ventana_base("Jugadores por Equipo", 520, 450)
    cols = ("Equipo", "Jugador", "N° en equipo")
    tree, _ = _treeview_con_scroll(v, cols)
 
    for col in cols:
        tree.heading(col, text=col, anchor="w")
        tree.column(col, width=160, anchor="w")
 
    for equipo, jugadores in sorted(datos.items()):
        for idx, jugador in enumerate(jugadores, 1):
            tree.insert("", tk.END, values=(equipo if idx == 1 else "", jugador, idx))
 
    _colorear_filas(tree)
 
 
def mostrar_tabla():
    tabla = calcular_tabla()
    if not tabla:
        return
 
    v    = _ventana_base("Tabla de Posiciones", 860, 420)
    cols = ("Pos", "Equipo", "PTS", "PJ", "PG", "PE", "PP", "GF", "GC", "DG")
    tree, _ = _treeview_con_scroll(v, cols)
 
    anchos = {"Pos": 40, "Equipo": 180, "PTS": 55, "PJ": 45,
              "PG": 45, "PE": 45, "PP": 45, "GF": 45, "GC": 45, "DG": 50}
    for col in cols:
        tree.heading(col, text=col, anchor="center")
        tree.column(col, width=anchos[col], anchor="center")
 
    equipos_ord = sorted(tabla.items(),
                         key=lambda x: (x[1]["PTS"], x[1]["GF"] - x[1]["GC"]),
                         reverse=True)
 
    for pos, (equipo, d) in enumerate(equipos_ord, 1):
        dg = d["GF"] - d["GC"]
        tree.insert("", tk.END,
                    values=(pos, equipo, d["PTS"], d["PJ"], d["PG"],
                            d["PE"], d["PP"], d["GF"], d["GC"],
                            f"+{dg}" if dg > 0 else str(dg)))
 
    _colorear_filas(tree)
 
    
    hijos = tree.get_children()
    if hijos:
        tree.tag_configure("lider", background="#1a472a", foreground=COLOR_VERDE)
        tree.item(hijos[0], tags=("lider",))
 
 
def mostrar_estadisticas():
    tabla = calcular_tabla()
    if not tabla:
        return
 
    goleador  = max(tabla.items(), key=lambda x: x[1]["GF"])
    defensa   = min(tabla.items(), key=lambda x: x[1]["GC"])
    lider_pts = max(tabla.items(), key=lambda x: x[1]["PTS"])
 
    v = _ventana_base("Estadísticas Destacadas", 420, 260)
 
    stats = [
        ("⚽  Equipo más goleador",  goleador[0],  f"{goleador[1]['GF']} goles a favor"),
        ("🛡️  Mejor defensa",        defensa[0],   f"{defensa[1]['GC']} goles en contra"),
        ("🏆  Líder del torneo",      lider_pts[0], f"{lider_pts[1]['PTS']} puntos"),
    ]
 
    for titulo, equipo, detalle in stats:
        bloque = tk.Frame(v, bg=COLOR_PANEL, bd=0, relief="flat")
        bloque.pack(fill="x", padx=15, pady=6)
 
        tk.Label(bloque, text=titulo,
                 bg=COLOR_PANEL, fg=COLOR_VERDE,
                 font=("Consolas", 9, "bold")).pack(anchor="w", padx=10, pady=(6, 0))
 
        tk.Label(bloque, text=equipo,
                 bg=COLOR_PANEL, fg=COLOR_TEXTO,
                 font=("Consolas", 12, "bold")).pack(anchor="w", padx=10)
 
        tk.Label(bloque, text=detalle,
                 bg=COLOR_PANEL, fg="#aaaaaa",
                 font=("Consolas", 9)).pack(anchor="w", padx=10, pady=(0, 6))
 
 

 
def menu_principal():
    raiz = tk.Tk()
    raiz.title("Sistema de Gestión de Fútbol")
    raiz.geometry("340x380")
    raiz.configure(bg=COLOR_FONDO)
    raiz.resizable(False, False)
 
    # ── Encabezado ──
    tk.Label(raiz, text="⚽  FÚTBOL",
             bg=COLOR_FONDO, fg=COLOR_VERDE,
             font=("Consolas", 22, "bold")).pack(pady=(20, 2))
 
    tk.Label(raiz, text="Sistema de Gestión",
             bg=COLOR_FONDO, fg="#888888",
             font=("Consolas", 10)).pack(pady=(0, 20))
 
    
    opciones = [
        ("Ver Equipos",        mostrar_equipos),
        ("Ver Jugadores",      mostrar_jugadores),
        ("Tabla de Posiciones",mostrar_tabla),
        ("Estadísticas",       mostrar_estadisticas),
    ]
 
    for texto, comando in opciones:
        btn = tk.Button(raiz, text=texto, command=comando,
                        bg=COLOR_ACENTO, fg=COLOR_TEXTO,
                        activebackground=COLOR_VERDE,
                        activeforeground=COLOR_FONDO,
                        font=("Consolas", 11),
                        relief="flat", cursor="hand2",
                        pady=8)
        btn.pack(fill="x", padx=30, pady=4)
 
    tk.Button(raiz, text="Salir", command=raiz.destroy,
              bg="#3a1a1a", fg="#ff6b6b",
              activebackground="#ff6b6b", activeforeground=COLOR_FONDO,
              font=("Consolas", 11),
              relief="flat", cursor="hand2",
              pady=8).pack(fill="x", padx=30, pady=(10, 4))
 
    raiz.mainloop()
 
 
if __name__ == "__main__":
    menu_principal()
 