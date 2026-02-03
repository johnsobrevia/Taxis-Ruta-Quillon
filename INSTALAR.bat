@echo off
title Instalador - Gestión de Taxis Ruta Quillón
color 0A

echo.
echo ==========================================
echo   INSTALACION SISTEMA DE GESTION TAXIS
echo ==========================================
echo.

REM Verificar permisos de administrador
net session >nul 2>&1
if %errorLevel% == 0 (
    echo [✓] Ejecutando como Administrador
) else (
    echo [!] Se requieren permisos de Administrador
    echo     Clic derecho → "Ejecutar como administrador"
    pause
    exit /b 1
)

echo.
echo Creando directorio de instalación...
mkdir "C:\GestionTaxis" 2>nul
if exist "C:\GestionTaxis" (
    echo [✓] Directorio creado: C:\GestionTaxis
) else (
    echo [✗] Error al crear directorio
    pause
    exit /b 1
)

echo.
echo Copiando archivos...
copy "GestionTaxisRutaQuillon.exe" "C:\GestionTaxis\" >nul
if exist "C:\GestionTaxis\GestionTaxisRutaQuillon.exe" (
    echo [✓] Ejecutable copiado correctamente
) else (
    echo [✗] Error al copiar ejecutable
    pause
    exit /b 1
)

echo.
echo Creando accesos directos...

REM Acceso directo en escritorio
powershell "$s=(New-Object -COM WScript.Shell).CreateShortcut('%userprofile%\Desktop\Gestión Taxis.lnk'); $s.TargetPath='C:\GestionTaxis\GestionTaxisRutaQuillon.exe'; $s.WorkingDirectory='C:\GestionTaxis'; $s.Description='Sistema de Gestión de Taxis'; $s.Save()" 2>nul
if exist "%userprofile%\Desktop\Gestión Taxis.lnk" (
    echo [✓] Acceso directo creado en escritorio
) else (
    echo [!] No se pudo crear acceso directo en escritorio
)

REM Acceso directo en menú inicio
powershell "$s=(New-Object -COM WScript.Shell).CreateShortcut('%appdata%\Microsoft\Windows\Start Menu\Programs\Gestión Taxis.lnk'); $s.TargetPath='C:\GestionTaxis\GestionTaxisRutaQuillon.exe'; $s.WorkingDirectory='C:\GestionTaxis'; $s.Description='Sistema de Gestión de Taxis'; $s.Save()" 2>nul
if exist "%appdata%\Microsoft\Windows\Start Menu\Programs\Gestión Taxis.lnk" (
    echo [✓] Acceso directo creado en menú inicio
) else (
    echo [!] No se pudo crear acceso directo en menú inicio
)

echo.
echo ==========================================
echo       ¡INSTALACION COMPLETADA!
echo ==========================================
echo.
echo Puede acceder a la aplicación desde:
echo  • Icono en el escritorio: "Gestión Taxis"
echo  • Menú inicio: "Gestión Taxis"
echo  • Directamente: C:\GestionTaxis\GestionTaxisRutaQuillon.exe
echo.
echo La base de datos se creará automáticamente
echo en el primer uso.
echo.

set /p launch="¿Desea abrir la aplicación ahora? (S/N): "
if /I "%launch%"=="S" (
    echo.
    echo Iniciando aplicación...
    start "" "C:\GestionTaxis\GestionTaxisRutaQuillon.exe"
)

echo.
echo Presione cualquier tecla para salir...
pause >nul