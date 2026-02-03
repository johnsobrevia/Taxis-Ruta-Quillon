# 🖥️ Guía de Instalación en Otros PCs

## 📋 **Opción 1: Instalación Simple (Recomendada)**

### Para Usuarios Finales - Archivo Ejecutable

**El ejecutable `GestionTaxisRutaQuillon.exe` es completamente autónomo y no requiere instalación de Python.**

#### Pasos:
1. **Copiar el archivo** `GestionTaxisRutaQuillon.exe` al PC de destino
2. **Colocar en una carpeta** (ej: `C:\Programas\GestionTaxis\`)
3. **Doble clic** para ejecutar
4. **Primera vez**: Se creará automáticamente la base de datos `taxis.db`

#### Métodos de Transferencia:
- **USB**: Copiar archivo en pendrive y transferir
- **Red**: Compartir carpeta en red local
- **Email**: Enviar por correo (si el tamaño lo permite)
- **Cloud**: Subir a Google Drive, OneDrive, etc.

---

## 📋 **Opción 2: Instalación desde Código**

### Para Desarrolladores o PCs con Python

#### Requisitos Previos:
- **Python 3.8** o superior
- **Conexión a Internet** (para instalar dependencias)

#### Pasos Completos:

1. **Instalar Python** (si no está instalado):
   - Descargar desde [python.org](https://www.python.org/downloads/)
   - ✅ Marcar "Add Python to PATH" durante instalación

2. **Transferir archivos del proyecto**:
   ```
   📁 Carpeta del proyecto/
   ├── main.py
   ├── requirements.txt
   ├── README.md
   └── .gitignore
   ```

3. **Abrir PowerShell/CMD** en la carpeta del proyecto

4. **Crear entorno virtual** (recomendado):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

5. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

6. **Ejecutar aplicación**:
   ```bash
   python main.py
   ```

---

## 📋 **Opción 3: Distribución Masiva**

### Para Instalar en Múltiples PCs

#### Crear Paquete de Distribución:
1. **Crear carpeta** `TaxisRutaQuillon_v1.0`
2. **Incluir archivos**:
   ```
   📁 TaxisRutaQuillon_v1.0/
   ├── GestionTaxisRutaQuillon.exe
   ├── INSTRUCCIONES.txt
   └── INSTALAR.bat
   ```

3. **Crear `INSTRUCCIONES.txt`**:
   ```
   SISTEMA DE GESTIÓN DE TAXIS - RUTA QUILLÓN
   
   INSTALACIÓN:
   1. Ejecutar INSTALAR.bat como Administrador
   2. La aplicación se instalará en C:\GestionTaxis\
   3. Buscar "Gestión Taxis" en el menú inicio
   
   USO DIARIO:
   - Doble clic en el ícono del escritorio
   - O buscar "Gestión Taxis" en menú inicio
   
   SOPORTE: [tu-email@empresa.com]
   ```

4. **Crear `INSTALAR.bat`**:
   ```batch
   @echo off
   echo Instalando Sistema de Gestión de Taxis...
   
   REM Crear directorio de instalación
   mkdir "C:\GestionTaxis" 2>nul
   
   REM Copiar ejecutable
   copy "GestionTaxisRutaQuillon.exe" "C:\GestionTaxis\"
   
   REM Crear acceso directo en escritorio
   powershell "$s=(New-Object -COM WScript.Shell).CreateShortcut('%userprofile%\Desktop\Gestión Taxis.lnk'); $s.TargetPath='C:\GestionTaxis\GestionTaxisRutaQuillon.exe'; $s.Save()"
   
   REM Crear acceso directo en menú inicio
   powershell "$s=(New-Object -COM WScript.Shell).CreateShortcut('%appdata%\Microsoft\Windows\Start Menu\Programs\Gestión Taxis.lnk'); $s.TargetPath='C:\GestionTaxis\GestionTaxisRutaQuillon.exe'; $s.Save()"
   
   echo.
   echo ¡Instalación completada!
   echo Busque "Gestión Taxis" en el menú inicio o use el ícono del escritorio
   pause
   ```

---

## 🔧 **Solución de Problemas**

### Problemas Comunes:

#### ❌ "No se puede ejecutar el archivo"
**Causa**: Windows bloquea archivos descargados de Internet
**Solución**: 
1. Clic derecho en `GestionTaxisRutaQuillon.exe`
2. Propiedades → Desbloquear → Aceptar

#### ❌ "Falta MSVCR140.dll" o similar
**Causa**: Faltan bibliotecas de Visual C++
**Solución**: 
1. Descargar [Microsoft Visual C++ Redistributable](https://docs.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)
2. Instalar y reiniciar

#### ❌ "Error al abrir base de datos"
**Causa**: Permisos de escritura
**Solución**:
1. Ejecutar como Administrador la primera vez
2. O colocar en carpeta con permisos de escritura

#### ❌ Python no funciona (Opción 2)
**Solución**:
1. Verificar instalación: `python --version`
2. Reinstalar Python con "Add to PATH" marcado

---

## 📁 **Ubicación de Archivos**

### Archivos Creados por la Aplicación:
- **Base de datos**: `taxis.db` (en la misma carpeta que el .exe)
- **Configuración**: Se crea automáticamente al primer uso

### Backup Recomendado:
- **Respaldar** `taxis.db` regularmente
- **Copiar** a ubicación segura (nube, otro disco)

---

## 🚀 **Instalación Empresarial**

### Para Red de Oficinas:
1. **Servidor central**: Colocar ejecutable en carpeta compartida
2. **Acceso directo**: Crear en cada PC apuntando al servidor
3. **Base de datos**: Centralizada o local según necesidad

### Comando para múltiples PCs:
```batch
REM Instalar desde red
\\servidor\software\TaxisRutaQuillon\INSTALAR.bat
```

---

## ✅ **Verificación de Instalación**

### Checklist Post-Instalación:
- [ ] Aplicación abre sin errores
- [ ] Se pueden agregar móviles
- [ ] Funciona el drag & drop
- [ ] Cronómetro cuenta correctamente
- [ ] Base de datos se crea automáticamente

### Primera Configuración:
1. **Abrir aplicación**
2. **Agregar móvil de prueba**: Escribir "001" y presionar "+"
3. **Probar arrastrar** a un paradero
4. **Verificar cronómetro** funciona
5. **Cerrar y reabrir** para confirmar persistencia