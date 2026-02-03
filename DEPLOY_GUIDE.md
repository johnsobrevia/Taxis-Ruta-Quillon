# 📋 Guía de Configuración GitHub y Distribución

## 🚀 Subir Proyecto a GitHub

### Paso 1: Crear Repositorio en GitHub
1. Ve a [GitHub.com](https://github.com) y inicia sesión
2. Haz clic en el botón "+" en la esquina superior derecha
3. Selecciona "New repository"
4. Nombra tu repositorio: `taxis-ruta-quillon`
5. Marca como "Public" o "Private" según prefieras
6. NO marques "Add a README file" (ya tenemos uno)
7. Haz clic en "Create repository"

### Paso 2: Conectar tu Proyecto Local con GitHub
Ejecuta estos comandos en tu terminal (desde la carpeta del proyecto):

```bash
# Agregar origen remoto (reemplaza [tu-usuario] con tu nombre de usuario de GitHub)
git remote add origin https://github.com/[tu-usuario]/taxis-ruta-quillon.git

# Subir el código por primera vez
git push -u origin master
```

### Paso 3: Configurar Git (si es primera vez)
Si es la primera vez usando Git, configura tu identidad:

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu-email@ejemplo.com"
```

## 📦 Distribución como Aplicación de Escritorio

### Opción 1: Usando Flet Pack (Recomendado)
```bash
# El comando que está ejecutándose actualmente:
flet pack main.py --name "GestionTaxisRutaQuillon"
```

**Resultado**: Se creará un archivo ejecutable en la carpeta `dist/`

### Opción 2: Usando PyInstaller Directo
```bash
pyinstaller --onefile --noconsole --name "GestionTaxis" main.py
```

### Opción 3: Crear Instalador con NSIS (Avanzado)
Para crear un instalador profesional de Windows:
1. Instalar NSIS (Nullsoft Scriptable Install System)
2. Crear script .nsi personalizado
3. Generar instalador .exe

## 🔄 Flujo de Desarrollo Recomendado

### Para Actualizaciones Futuras:
```bash
# 1. Hacer cambios en el código
# 2. Agregar cambios a Git
git add .

# 3. Crear commit con descripción
git commit -m "Descripción de los cambios"

# 4. Subir cambios
git push origin master

# 5. Crear nueva versión ejecutable
flet pack main.py --name "GestionTaxisRutaQuillon"
```

## 📁 Estructura Final del Proyecto

```
taxis-ruta-quillon/
├── .git/                    # Control de versiones
├── .gitignore              # Archivos ignorados
├── main.py                 # Código principal
├── requirements.txt        # Dependencias
├── README.md              # Documentación
├── DEPLOY_GUIDE.md        # Esta guía
├── build/                 # Archivos temporales de construcción
└── dist/                  # Ejecutables generados
    └── GestionTaxisRutaQuillon.exe  # Aplicación final
```

## 🎯 Próximos Pasos

1. **Configurar GitHub**: Seguir Paso 1 y 2 arriba
2. **Probar Ejecutable**: Una vez termine la compilación
3. **Crear Release**: En GitHub, crear una release con el ejecutable
4. **Distribución**: Compartir el link de descarga

## 🛠️ Solución de Problemas

### Si falta Git:
- Descargar desde [git-scm.com](https://git-scm.com/)

### Si hay errores de compilación:
```bash
# Reinstalar dependencias
pip uninstall flet pyinstaller
pip install flet pyinstaller --upgrade
```

### Para versiones específicas:
- Crear tags en Git: `git tag v1.0.0`
- Subir tags: `git push origin --tags`