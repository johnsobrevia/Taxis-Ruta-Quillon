@echo off
title Solucionador de Problemas - Gestión Taxis
color 0C

echo.
echo ==========================================
echo   SOLUCIONADOR DE PROBLEMAS DE BASE DE DATOS
echo ==========================================
echo.

echo PROBLEMA: "table moviles has 5 columns but 4 values were supplied"
echo.
echo SOLUCION: Eliminar base de datos corrupta para crear una nueva
echo.

REM Buscar archivos de base de datos
set "found_db=0"

if exist "taxis.db" (
    echo [!] Encontrada base de datos: taxis.db
    set "found_db=1"
)

if exist "C:\GestionTaxis\taxis.db" (
    echo [!] Encontrada base de datos: C:\GestionTaxis\taxis.db
    set "found_db=1"
)

if "%found_db%"=="0" (
    echo [i] No se encontraron bases de datos para limpiar
    echo     El problema podría estar resuelto
    goto end
)

echo.
echo ADVERTENCIA: Esto eliminará TODOS los datos guardados
echo              (móviles, estados, tiempos de espera)
echo.

set /p confirm="¿Está seguro de continuar? (S/N): "
if /I not "%confirm%"=="S" (
    echo Operación cancelada
    goto end
)

echo.
echo Eliminando bases de datos corruptas...

if exist "taxis.db" (
    del "taxis.db" 2>nul
    if not exist "taxis.db" (
        echo [✓] taxis.db eliminada correctamente
    ) else (
        echo [✗] No se pudo eliminar taxis.db
    )
)

if exist "C:\GestionTaxis\taxis.db" (
    del "C:\GestionTaxis\taxis.db" 2>nul
    if not exist "C:\GestionTaxis\taxis.db" (
        echo [✓] C:\GestionTaxis\taxis.db eliminada correctamente
    ) else (
        echo [✗] No se pudo eliminar C:\GestionTaxis\taxis.db
    )
)

echo.
echo ==========================================
echo           ¡PROBLEMA SOLUCIONADO!
echo ==========================================
echo.
echo Al abrir la aplicación nuevamente:
echo  • Se creará automáticamente una nueva base de datos
echo  • El error "5 columns but 4 values" desaparecerá
echo  • Deberá ingresar los móviles nuevamente
echo.

set /p launch="¿Desea abrir la aplicación ahora? (S/N): "
if /I "%launch%"=="S" (
    echo.
    echo Iniciando aplicación...
    if exist "GestionTaxisRutaQuillon.exe" (
        start "" "GestionTaxisRutaQuillon.exe"
    ) else if exist "C:\GestionTaxis\GestionTaxisRutaQuillon.exe" (
        start "" "C:\GestionTaxis\GestionTaxisRutaQuillon.exe"
    ) else (
        echo No se encontró la aplicación
    )
)

:end
echo.
echo Presione cualquier tecla para salir...
pause >nul