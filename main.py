import flet as ft
import flet
import sqlite3
from datetime import datetime, timedelta
import asyncio

# --- CONFIGURACIÓN DE PARADEROS ---
# Puedes agregar o quitar nombres aquí y la app se ajustará sola.
NOMBRES_PARADEROS = [
    "00", "Portales", "Mardones", "Avendaño", "012", 
    "020", "030", "040", "050", "060", "090"
]

# --- INICIALIZACIÓN DE BASE DE DATOS ---
def init_db():
    conn = sqlite3.connect("taxis.db", check_same_thread=False)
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
    # Agregar columna si no existe (para compatibilidad con DB existente)
    try:
        cursor.execute('ALTER TABLE moviles ADD COLUMN tiempo_pausado INTEGER DEFAULT 0')
        conn.commit()
    except sqlite3.OperationalError:
        pass  # La columna ya existe
    conn.commit()
    return conn

conn = init_db()

class TaxiApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.paraderos_columns = []
        self.lista_disponibles = None
        
        # Paleta de colores neón
        self.colores_neon = [
            "#FF0080",  # Rosa neón
            "#00FF80",  # Verde neón
            "#8000FF",  # Púrpura neón
            "#FF8000",  # Naranja neón
            "#00FFFF",  # Cian neón
            "#FFFF00",  # Amarillo neón
            "#FF0040",  # Rojo neón
            "#40FF00",  # Lima neón
            "#0080FF",  # Azul neón
            "#FF4000",  # Rojo-naranja neón
            "#8040FF",  # Violeta neón
            "#00FF40",  # Verde claro neón
            "#FF0020",  # Rojo intenso neón
            "#20FF00",  # Verde lima brillante
            "#0020FF",  # Azul eléctrico
            "#FF2000",  # Rojo fuego neón
            "#00FF20",  # Verde esmeralda neón
            "#2000FF",  # Azul real neón
            "#FF6000",  # Naranja fuerte neón
            "#60FF00",  # Verde chartreuse
            "#0060FF",  # Azul dodger neón
            "#FF0060",  # Magenta profundo
            "#00FF60",  # Verde spring neón
            "#6000FF",  # Violeta azulado
            "#FFA000",  # Ámbar neón
            "#A0FF00",  # Verde amarillento neón
            "#00A0FF",  # Azul cielo neón
            "#FFA040",  # Coral neón
            "#A0FF40",  # Verde pastel neón
            "#40A0FF"   # Azul celeste neón
        ]
        
        self.setup_ui()
        self.page.run_task(self.actualizar_reloj_loop)

    async def actualizar_reloj_loop(self):
        while True:
            await asyncio.sleep(5)
            self.actualizar_tablero()

    def db_execute(self, query, params=()):
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        return cursor

    def calcular_espera(self, ts, estado, tiempo_pausado=0):
        try:
            llegada = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
            
            if estado == "STANDBY":
                # Si está pausado, mostrar el tiempo pausado sin incrementar
                total_segundos = tiempo_pausado
            else:
                # Si no está pausado, calcular tiempo actual + tiempo pausado previo
                diff = datetime.now() - llegada
                total_segundos = int(diff.total_seconds()) + tiempo_pausado
            
            minutos = total_segundos // 60
            segundos = total_segundos % 60
            if minutos > 0:
                return f"{minutos}m {segundos}s", total_segundos
            else:
                return f"{segundos}s", total_segundos
        except:
            return "0s", 0

    def crear_card_movil(self, datos):
        # Extraer datos incluyendo tiempo_pausado si existe
        if len(datos) >= 5:
            id_m, estado, p_id, ts, tiempo_pausado = datos[:5]
        else:
            id_m, estado, p_id, ts = datos[:4]
            tiempo_pausado = 0
        
        is_standby = estado == "STANDBY"
        texto_tiempo, min_puros = self.calcular_espera(ts, estado, tiempo_pausado)
        
        # Seleccionar color neón basado en el ID del móvil
        color_index = int(str(id_m)) % len(self.colores_neon)
        color_neon = self.colores_neon[color_index]
        
        # Color para el tiempo
        color_tiempo = ft.Colors.ORANGE if min_puros > 30 else ft.Colors.WHITE
        
        # Color de la tarjeta según estado
        bgcolor_card = "#1A1A1A" if is_standby else "#2A2A2A"
        opacity_card = 0.7 if is_standby else 1.0

        return ft.Draggable(
            group="taxis",
            data=str(id_m),
            content=ft.Card(
                elevation=6,
                opacity=opacity_card,
                content=ft.Container(
                    padding=10, width=160,
                    bgcolor=bgcolor_card,
                    border=ft.border.all(2, color_neon),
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
                            ft.Container(
                                content=ft.IconButton(
                                    icon=ft.Icons.PAUSE if not is_standby else ft.Icons.PLAY_ARROW,
                                    icon_color=ft.Colors.BLACK,
                                    bgcolor="#4a504e",
                                    icon_size=12,
                                    on_click=lambda _: self.toggle_standby(id_m, estado)
                                ),
                                width=32,
                                height=32
                            ),
                            ft.Container(
                                content=ft.IconButton(
                                    icon=ft.Icons.SEND,
                                    icon_color=ft.Colors.BLACK,
                                    bgcolor="#367f67",
                                    icon_size=12,
                                    on_click=lambda _: self.cambiar_estado(id_m, "VIAJE")
                                ),
                                width=32,
                                height=32
                            ),
                            ft.Container(
                                content=ft.IconButton(
                                    icon=ft.Icons.DELETE,
                                    icon_color=ft.Colors.WHITE,
                                    bgcolor="#FF4444",
                                    icon_size=12,
                                    on_click=lambda _: self.eliminar_taxi(id_m)
                                ),
                                width=32,
                                height=32
                            ),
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
            # Marcar como disponible con timestamp actualizado en lugar de eliminar, resetear tiempo_pausado
            ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.db_execute("UPDATE moviles SET estado = 'DISPONIBLE', paradero_id = 0, ultimo_reporte = ?, tiempo_pausado = 0 WHERE id_movil = ?", (ahora, id_movil))
        else:
            self.db_execute("UPDATE moviles SET estado = ?, paradero_id = ? WHERE id_movil = ?", (nuevo_estado, paradero, id_movil))
        self.actualizar_tablero()

    def toggle_standby(self, id_movil, estado_actual):
        if estado_actual != "STANDBY":
            # Pausar: cambiar a STANDBY y guardar tiempo actual
            cursor = self.db_execute("SELECT ultimo_reporte, tiempo_pausado FROM moviles WHERE id_movil = ?", (id_movil,))
            result = cursor.fetchone()
            if result:
                ts, tiempo_pausado_previo = result
                try:
                    llegada = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
                    diff = datetime.now() - llegada
                    tiempo_actual = int(diff.total_seconds()) + (tiempo_pausado_previo or 0)
                    self.db_execute("UPDATE moviles SET estado = ?, tiempo_pausado = ? WHERE id_movil = ?", 
                                  ("STANDBY", tiempo_actual, id_movil))
                except:
                    self.db_execute("UPDATE moviles SET estado = ? WHERE id_movil = ?", ("STANDBY", id_movil))
        else:
            # Reanudar: calcular nuevo ultimo_reporte para que continúe el cronómetro
            cursor = self.db_execute("SELECT tiempo_pausado FROM moviles WHERE id_movil = ?", (id_movil,))
            result = cursor.fetchone()
            if result:
                tiempo_pausado = result[0] or 0
                # Calcular nuevo timestamp: ahora - tiempo_pausado_en_segundos
                ahora = datetime.now()
                nuevo_inicio = ahora - timedelta(seconds=tiempo_pausado)
                self.db_execute("UPDATE moviles SET estado = ?, ultimo_reporte = ?, tiempo_pausado = 0 WHERE id_movil = ?", 
                              ("DISPONIBLE", nuevo_inicio.strftime("%Y-%m-%d %H:%M:%S"), id_movil))
            else:
                self.db_execute("UPDATE moviles SET estado = ?, ultimo_reporte = ?, tiempo_pausado = 0 WHERE id_movil = ?", 
                              ("DISPONIBLE", datetime.now().strftime("%Y-%m-%d %H:%M:%S"), id_movil))
        self.actualizar_tablero()

    def eliminar_taxi(self, id_movil):
        """Elimina definitivamente el taxi de la base de datos"""
        self.db_execute("DELETE FROM moviles WHERE id_movil = ?", (id_movil,))
        self.actualizar_tablero()

    def reset_diario(self):
        self.db_execute("DELETE FROM moviles")
        self.actualizar_tablero()

    def on_drag_accept(self, e):
        try:
            # e.data es del DragTarget (paradero), necesitamos el data del source
            id_movil = e.src.data if hasattr(e.src, 'data') else e.src_id
            paradero_dest_idx = int(e.control.data)
            self.cambiar_estado(id_movil, "PARADERO", paradero_dest_idx)
        except Exception as ex:
            print(f"Error en drag accept: {ex}")

    def on_drag_will_accept(self, e):
        # Siempre acepta el drag (simplificado)
        return True

    def actualizar_tablero(self):
        self.lista_disponibles.controls.clear()
        for col in self.paraderos_columns:
            col.content.content.controls[2].controls.clear()

        # Obtener todos los móviles y ordenarlos por tiempo total de espera
        cursor = self.db_execute("SELECT id_movil, estado, paradero_id, ultimo_reporte, tiempo_pausado FROM moviles")
        moviles_data = cursor.fetchall()
        
        # Calcular tiempo total para cada móvil y ordenar
        moviles_con_tiempo = []
        for m in moviles_data:
            id_movil, estado, paradero_id, ultimo_reporte, tiempo_pausado = m
            _, tiempo_total = self.calcular_espera(ultimo_reporte, estado, tiempo_pausado or 0)
            moviles_con_tiempo.append((tiempo_total, m))
        
        # Ordenar por tiempo total descendente (mayor tiempo primero)
        moviles_con_tiempo.sort(key=lambda x: x[0], reverse=True)
        
        # Crear cards con el orden correcto
        for tiempo_total, m in moviles_con_tiempo:
            card = self.crear_card_movil(m)
            if m[1] == "DISPONIBLE" or (m[1] == "STANDBY" and m[2] == 0):
                self.lista_disponibles.controls.append(card)
            elif m[1] == "PARADERO" or (m[1] == "STANDBY" and m[2] > 0):
                idx = m[2] - 1
                if idx < len(self.paraderos_columns):
                    self.paraderos_columns[idx].content.content.controls[2].controls.append(card)
        self.page.update()

    def setup_ui(self):
        self.page.title = "Control de Taxis Ruta Quillón - Gestión FIFO"
        self.page.theme_mode = ft.ThemeMode.DARK
        self.page.window_maximized = True
        
        self.new_movil_input = ft.TextField(
            label="Unidad", width=100, 
            on_submit=lambda e: self.reportar_movil(e.control.value),
            border_color=ft.Colors.AMBER
        )
        
        self.lista_disponibles = ft.Column(scroll=ft.ScrollMode.AUTO, spacing=8, expand=True)
        
        sidebar = ft.Container(
            content=ft.Column([
                ft.Text("MÓVILES", size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER),
                ft.Row([self.new_movil_input, ft.Button("+", on_click=lambda _: self.reportar_movil(self.new_movil_input.value))]),
                ft.Divider(),
                self.lista_disponibles
            ]),
            width=180, padding=8, bgcolor=ft.Colors.BLACK
        )

        # Generar Paraderos dinámicamente
        for i, nombre in enumerate(NOMBRES_PARADEROS):
            target = ft.DragTarget(
                group="taxis", data=str(i+1), 
                on_accept=self.on_drag_accept,
                on_will_accept=self.on_drag_will_accept,
                content=ft.Container(
                    width=150, bgcolor="#404040AA", border_radius=8, padding=8,
                    content=ft.Column([
                        ft.Text(nombre, weight=ft.FontWeight.BOLD, size=12, color=ft.Colors.WHITE),
                        ft.Divider(height=1),
                        ft.Column(scroll=ft.ScrollMode.AUTO, expand=True, spacing=3)
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
                )
            )
            self.paraderos_columns.append(target)

        self.page.add(
            ft.AppBar(
                title=ft.Text("Control de Taxis Ruta Quillón"),
                actions=[ft.Button("REINICIAR DÍA", on_click=lambda _: self.reset_diario())]
            ),
            ft.Row([
                sidebar,
                ft.Row(self.paraderos_columns, scroll=ft.ScrollMode.ALWAYS, expand=True, spacing=8)
            ], expand=True)
        )
        self.actualizar_tablero()

if __name__ == "__main__":
    ft.app(target=TaxiApp)