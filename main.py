import flet as ft
import sqlite3
from datetime import datetime
import asyncio
import os
import sys

# --- CONFIGURACIÓN DE RUTAS PARA COMPILACIÓN ---
def get_db_path():
    # Esto asegura que la DB se cree junto al ejecutable o el script
    if getattr(sys, 'frozen', False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, "taxis.db")

DB_PATH = get_db_path()

# --- CONFIGURACIÓN DE PARADEROS ---
NOMBRES_PARADEROS = [
    "00", "Portales", "Mardones", "Avendaño", "012", 
    "020", "030", "040", "050", "060", "090"
]

# --- INICIALIZACIÓN DE BASE DE DATOS ---
def init_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS moviles (
            id_movil TEXT PRIMARY KEY,
            estado TEXT, 
            paradero_id INTEGER,
            ultimo_reporte TIMESTAMP,
            tiempo_pausado INTEGER DEFAULT 0
        )
    ''')
    try:
        cursor.execute('ALTER TABLE moviles ADD COLUMN tiempo_pausado INTEGER DEFAULT 0')
    except sqlite3.OperationalError:
        pass  
    conn.commit()
    return conn

class TaxiApp:
    def __init__(self, page: ft.Page, conn):
        self.page = page
        self.conn = conn
        self.paraderos_columns = []
        self.lista_disponibles = None
        
        # Paleta de colores neón (se mantiene igual)
        self.colores_neon = [
            "#FF0080", "#00FF80", "#8000FF", "#FF8000", "#00FFFF", "#FFFF00",
            "#FF0040", "#40FF00", "#0080FF", "#FF4000", "#8040FF", "#00FF40",
            "#FF0020", "#20FF00", "#0020FF", "#FF2000", "#00FF20", "#2000FF",
            "#FF6000", "#60FF00", "#0060FF", "#FF0060", "#00FF60", "#6000FF",
            "#FFA000", "#A0FF00", "#00A0FF", "#FFA040", "#A0FF40", "#40A0FF"
        ]
        
        self.setup_ui()
        # Usamos self.page.run_task para el loop asíncrono
        self.page.run_task(self.actualizar_reloj_loop)

    async def actualizar_reloj_loop(self):
        while True:
            await asyncio.sleep(5)
            self.actualizar_tablero()

    def db_execute(self, query, params=()):
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        self.conn.commit()
        return cursor

    def calcular_espera(self, ts, estado, tiempo_pausado=0):
        try:
            llegada = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
            if estado == "STANDBY":
                total_segundos = tiempo_pausado
            else:
                diff = datetime.now() - llegada
                total_segundos = int(diff.total_seconds()) + (tiempo_pausado or 0)
            
            minutos = total_segundos // 60
            segundos = total_segundos % 60
            return (f"{minutos}m {segundos}s" if minutos > 0 else f"{segundos}s"), total_segundos
        except:
            return "0s", 0

    def crear_card_movil(self, datos):
        id_m, estado, p_id, ts, tiempo_pausado = datos if len(datos) == 5 else (*datos, 0)
        is_standby = estado == "STANDBY"
        texto_tiempo, min_puros = self.calcular_espera(ts, estado, tiempo_pausado)
        
        color_neon = self.colores_neon[int(str(id_m)) % len(self.colores_neon)]
        color_tiempo = ft.Colors.ORANGE if min_puros > 1800 else ft.Colors.WHITE # 30 min = 1800s
        
        bgcolor_card = "#1A1A1A" if is_standby else "#2A2A2A"

        return ft.Draggable(
            group="taxis",
            data=str(id_m),
            content=ft.Card(
                elevation=6,
                opacity=0.7 if is_standby else 1.0,
                bgcolor=bgcolor_card,
                content=ft.Container(
                    padding=10, width=160,
                    border=ft.Border.all(2, color_neon),
                    border_radius=8,
                    content=ft.Column([
                        ft.Row([
                            ft.Icon(ft.Icons.DIRECTIONS_CAR, color=color_neon, size=16),
                            ft.Text(f"Móvil {id_m}", weight=ft.FontWeight.BOLD, size=12, color=color_neon),
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ft.Row([
                            ft.Icon(ft.Icons.SCHEDULE, size=12, color=color_tiempo),
                            ft.Text(texto_tiempo, size=10, color=color_tiempo),
                        ]),
                        ft.Row([
                            ft.IconButton(ft.Icons.PAUSE if not is_standby else ft.Icons.PLAY_ARROW,
                                          icon_color=ft.Colors.BLACK, bgcolor="#4a504e", icon_size=14,
                                          width=35, height=35,
                                          on_click=lambda _: self.toggle_standby(id_m, estado)),
                            ft.IconButton(ft.Icons.SEND, icon_color=ft.Colors.BLACK,
                                          bgcolor="#367f67", icon_size=14,
                                          width=35, height=35,
                                          on_click=lambda _: self.cambiar_estado(id_m, "VIAJE")),
                            ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.WHITE,
                                          bgcolor="#FF4444", icon_size=14,
                                          width=35, height=35,
                                          on_click=lambda _: self.eliminar_taxi(id_m)),
                        ], alignment=ft.MainAxisAlignment.SPACE_EVENLY, spacing=5)
                    ], spacing=8)
                )
            )
        )

    def reportar_movil(self, id_movil):
        if not id_movil: return
        ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.db_execute("INSERT OR REPLACE INTO moviles (id_movil, estado, paradero_id, ultimo_reporte, tiempo_pausado) VALUES (?, 'DISPONIBLE', 0, ?, 0)", (id_movil, ahora))
        self.new_movil_input.value = ""
        self.actualizar_tablero()

    def cambiar_estado(self, id_movil, nuevo_estado, paradero=0):
        if nuevo_estado == "VIAJE":
            ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.db_execute("UPDATE moviles SET estado = 'DISPONIBLE', paradero_id = 0, ultimo_reporte = ?, tiempo_pausado = 0 WHERE id_movil = ?", (ahora, id_movil))
        else:
            self.db_execute("UPDATE moviles SET estado = ?, paradero_id = ? WHERE id_movil = ?", (nuevo_estado, paradero, id_movil))
        self.actualizar_tablero()

    def toggle_standby(self, id_movil, estado_actual):
        if estado_actual != "STANDBY":
            cursor = self.db_execute("SELECT ultimo_reporte, tiempo_pausado FROM moviles WHERE id_movil = ?", (id_movil,))
            result = cursor.fetchone()
            if result:
                ts, t_previo = result
                try:
                    llegada = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
                    t_actual = int((datetime.now() - llegada).total_seconds()) + (t_previo or 0)
                    self.db_execute("UPDATE moviles SET estado = ?, tiempo_pausado = ? WHERE id_movil = ?", ("STANDBY", t_actual, id_movil))
                except: pass
        else:
            # Al reanudar, mantener el tiempo_pausado acumulado y actualizar ultimo_reporte
            cursor = self.db_execute("SELECT tiempo_pausado FROM moviles WHERE id_movil = ?", (id_movil,))
            result = cursor.fetchone()
            tiempo_pausado = result[0] if result else 0
            self.db_execute("UPDATE moviles SET estado = ?, ultimo_reporte = ?, tiempo_pausado = ? WHERE id_movil = ?", 
                          ("DISPONIBLE", datetime.now().strftime("%Y-%m-%d %H:%M:%S"), tiempo_pausado, id_movil))
        self.actualizar_tablero()

    def eliminar_taxi(self, id_movil):
        self.db_execute("DELETE FROM moviles WHERE id_movil = ?", (id_movil,))
        self.actualizar_tablero()

    def reset_diario(self):
        self.db_execute("DELETE FROM moviles")
        self.actualizar_tablero()

    def on_drag_accept(self, e):
        try:
            id_movil = e.src.data
            paradero_dest_idx = int(e.control.data)
            self.cambiar_estado(id_movil, "PARADERO", paradero_dest_idx)
        except Exception as ex:
            print(f"Error: {ex}")

    def actualizar_tablero(self):
        if not self.lista_disponibles: return
        self.lista_disponibles.controls.clear()
        for col in self.paraderos_columns:
            col.content.content.controls[2].controls.clear()

        cursor = self.db_execute("SELECT id_movil, estado, paradero_id, ultimo_reporte, tiempo_pausado FROM moviles")
        moviles_data = cursor.fetchall()
        
        moviles_con_tiempo = []
        for m in moviles_data:
            _, t_total = self.calcular_espera(m[3], m[1], m[4] or 0)
            moviles_con_tiempo.append((t_total, m))
        
        moviles_con_tiempo.sort(key=lambda x: x[0], reverse=True)
        
        for _, m in moviles_con_tiempo:
            card = self.crear_card_movil(m)
            if m[1] == "DISPONIBLE" or (m[1] == "STANDBY" and m[2] == 0):
                self.lista_disponibles.controls.append(card)
            elif m[1] == "PARADERO" or (m[1] == "STANDBY" and m[2] > 0):
                idx = m[2] - 1
                if 0 <= idx < len(self.paraderos_columns):
                    self.paraderos_columns[idx].content.content.controls[2].controls.append(card)
        self.page.update()

    def setup_ui(self):
        self.page.title = "Control de Taxis Ruta Quillón"
        self.page.theme_mode = ft.ThemeMode.DARK
        
        self.new_movil_input = ft.TextField(
            label="Unidad", width=100, 
            on_submit=lambda e: self.reportar_movil(e.control.value),
            border_color=ft.Colors.AMBER
        )
        
        self.lista_disponibles = ft.Column(scroll=ft.ScrollMode.AUTO, spacing=8, expand=True)
        
        sidebar = ft.Container(
            content=ft.Column([
                ft.Text("MÓVILES", size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER),
                ft.Row([self.new_movil_input, ft.IconButton(ft.Icons.ADD, on_click=lambda _: self.reportar_movil(self.new_movil_input.value))]),
                ft.Divider(),
                self.lista_disponibles
            ]),
            width=200, padding=8, bgcolor=ft.Colors.BLACK
        )

        for i, nombre in enumerate(NOMBRES_PARADEROS):
            target = ft.DragTarget(
                group="taxis", data=str(i+1), 
                on_accept=self.on_drag_accept,
                content=ft.Container(
                    width=170, bgcolor="#222222", border_radius=8, padding=8,
                    content=ft.Column([
                        ft.Text(nombre, weight=ft.FontWeight.BOLD, size=12),
                        ft.Divider(height=1),
                        ft.Column(scroll=ft.ScrollMode.AUTO, expand=True, spacing=5)
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
                )
            )
            self.paraderos_columns.append(target)

        self.page.add(
            ft.AppBar(title=ft.Text("Sistema Gestión FIFO"), bgcolor=ft.Colors.BLUE_GREY,
                      actions=[ft.TextButton("REINICIAR DÍA", on_click=lambda _: self.reset_diario())]),
            ft.Row([
                sidebar,
                ft.Row(self.paraderos_columns, scroll=ft.ScrollMode.ALWAYS, expand=True, spacing=10)
            ], expand=True)
        )
        self.actualizar_tablero()

# --- FUNCIÓN MAIN WRAPPER ---
def main(page: ft.Page):
    conn = init_db()
    TaxiApp(page, conn)

if __name__ == "__main__":
    ft.run(main)