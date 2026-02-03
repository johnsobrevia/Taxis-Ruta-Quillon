# Sistema de Gestión de Taxis - Ruta Quillón

## Descripción
Aplicación de escritorio para la gestión y despacho de taxis con sistema FIFO (First In, First Out). Desarrollado con Flet (Python) para control en tiempo real del estado de móviles en diferentes paraderos.

## Características

### ✨ Funcionalidades Principales
- **Gestión de Móviles**: Agregar, pausar y eliminar taxis del sistema
- **Sistema FIFO**: Los taxis se despachan por orden de llegada
- **Cronómetro en Tiempo Real**: Muestra tiempo de espera con precisión de segundos
- **Drag & Drop**: Interfaz intuitiva para mover taxis entre paraderos
- **Pausa/Reanudación**: Control de cronómetro con persistencia del tiempo acumulado
- **Colores Neón**: 30 colores únicos para identificación visual de móviles

### 🎨 Interfaz
- Tema oscuro profesional
- Diseño responsivo optimizado para múltiples columnas
- Bordes neón personalizados para cada móvil
- Indicadores visuales de estado (disponible/pausado/en paradero)

### 💾 Persistencia
- Base de datos SQLite local
- Mantiene estado entre sesiones
- Historial de tiempos pausados

## Instalación

### Requisitos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Instalación desde código fuente
```bash
# Clonar el repositorio
git clone https://github.com/[tu-usuario]/taxis-ruta-quillon.git
cd taxis-ruta-quillon

# Crear entorno virtual
python -m venv .venv

# Activar entorno virtual
# En Windows:
.venv\Scripts\activate
# En macOS/Linux:
source .venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar aplicación
python main.py
```

### Instalación como aplicación de escritorio
Descarga el archivo ejecutable desde la sección [Releases](../../releases) para tu sistema operativo.

## Uso

### Paraderos Configurados
- **00**: Central
- **Portales**: Estación Portales
- **Mardones**: Sector Mardones
- **Avendaño**: Sector Avendaño
- **012, 020, 030, 040, 050, 060, 090**: Paraderos numerados

### Controles por Móvil
- **⏸️/▶️**: Pausar/Reanudar cronómetro
- **📤**: Enviar móvil a viaje (regresa a lista principal)
- **🗑️**: Eliminar móvil del sistema

### Flujo de Trabajo
1. **Agregar móvil**: Ingresar número de unidad y presionar "+"
2. **Asignar paradero**: Arrastrar móvil a columna de paradero
3. **Gestionar espera**: Usar botones de pausa según necesidad
4. **Despachar**: Usar botón enviar para completar servicio

## Desarrollo

### Estructura del Proyecto
```
App/
├── main.py              # Aplicación principal
├── requirements.txt     # Dependencias
├── .gitignore          # Archivos ignorados por Git
├── README.md           # Documentación
└── taxis.db            # Base de datos (generada automáticamente)
```

### Tecnologías
- **Flet**: Framework UI multiplataforma
- **SQLite**: Base de datos local
- **Python**: Lenguaje principal
- **Asyncio**: Actualizaciones en tiempo real

## Distribución

### Crear Ejecutable
```bash
# Instalar flet
pip install flet

# Generar aplicación de escritorio
flet pack main.py --name "Gestión Taxis Ruta Quillón" --icon app_icon.ico
```

## Licencia
Proyecto desarrollado para uso interno de Taxis Ruta Quillón.

## Soporte
Para soporte técnico o reportar problemas, crear un issue en este repositorio.