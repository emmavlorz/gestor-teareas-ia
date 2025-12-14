# 📋 Gestor de Tareas con Streamlit & SQLite

Una aplicación web profesional para gestionar tareas de forma eficiente, construida con **Streamlit** y **SQLite**. Permite crear, editar, completar y eliminar tareas con una interfaz intuitiva y moderna.

## 🛠️ Stack Tecnológico

- **Python 3.8+** - Lenguaje de programación
- **Streamlit** - Framework para crear aplicaciones web interactivas
- **SQLite** - Base de datos ligera y embebida
- **SQLite3** - Módulo nativo de Python para SQLite

## ✨ Características

- ✅ Crear nuevas tareas
- ✏️ Editar tareas existentes
- ✔️ Marcar tareas como completadas
- 🗑️ Eliminar tareas
- 📊 Panel de control con métricas
- 🔍 Filtrar tareas por estado (Todas, Pendientes, Completadas)
- 📈 Visualización del progreso de tareas completadas
- 💾 Persistencia de datos en SQLite

## 📋 Requisitos del Sistema

- **Python 3.8 o superior**
- **pip** (gestor de paquetes de Python)
- **Navegador web moderno** (Chrome, Firefox, Safari, Edge)
- **Conexión a internet** (solo para descargar las dependencias)

## 🚀 Instalación

### 1. Clonar o descargar el repositorio

```bash
git clone <URL-DEL-REPOSITORIO>
cd gestor_tareas
```

O si descargaste el archivo ZIP:

```bash
unzip gestor_tareas.zip
cd gestor_tareas
```

### 2. Crear un entorno virtual

#### En Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

#### En Windows (CMD):

```cmd
python -m venv venv
venv\Scripts\activate
```

#### En Windows (PowerShell):

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

Esto instalará automáticamente:
- `streamlit` - Framework web interactivo

## 🎯 Ejecución de la Aplicación

Una vez que hayas activado el entorno virtual e instalado las dependencias, ejecuta:

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`.

Si no se abre automáticamente, abre tu navegador y ve a: **http://localhost:8501**

### Detener la aplicación

Presiona `Ctrl + C` en la terminal donde ejecutaste la aplicación.

## 📁 Estructura del Proyecto

```
gestor_tareas/
│
├── app.py                 # Aplicación principal de Streamlit
├── database.py            # Funciones para manejar la base de datos SQLite
├── requirements.txt       # Dependencias del proyecto
├── tareas.db             # Base de datos SQLite (se crea automáticamente)
├── README.md             # Este archivo
└── __pycache__/          # Directorio de caché de Python (auto-generado)
```

### Descripción de archivos:

- **`app.py`**: Contiene toda la lógica de la interfaz web, callbacks de botones, renderización de tareas y gestión de session_state.

- **`database.py`**: Módulo con funciones para:
  - Inicializar la base de datos
  - Agregar, obtener, actualizar y eliminar tareas
  - Marcar tareas como completadas

- **`requirements.txt`**: Archivo de dependencias para instalar con `pip install`.

- **`tareas.db`**: Archivo SQLite que almacena todas las tareas (se crea automáticamente al ejecutar la app).

## 🗄️ Estructura de la Base de Datos

La tabla `tareas` tiene la siguiente estructura:

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT | Identificador único de la tarea |
| `tarea` | TEXT NOT NULL | Contenido de la tarea |
| `estado` | TEXT NOT NULL | Estado: 'Pendiente' o 'Completada' |
| `fecha_creacion` | TEXT NOT NULL | Fecha y hora de creación (zona horaria local) |

## 📖 Cómo Usar la Aplicación

### 1. Agregar una tarea

1. Escribe el texto de la tarea en el campo "Ingrese una nueva tarea"
2. Haz clic en el botón "➕ Agregar Tarea"
3. La tarea aparecerá en la sección "⏳ Tareas Pendientes"

### 2. Editar una tarea

1. En las "⏳ Tareas Pendientes", haz clic en "✏️ Editar"
2. Se abrirá un formulario con el texto actual pre-rellenado
3. Modifica el texto y haz clic en "💾 Guardar Cambios"
4. O haz clic en "❌ Cancelar Edición" para descartar cambios

### 3. Completar una tarea

1. En las "⏳ Tareas Pendientes", haz clic en "✅ Completar"
2. La tarea se moverá a "✨ Tareas Completadas"

### 4. Eliminar una tarea

1. Haz clic en "🗑️ Eliminar" en cualquier tarea
2. La tarea será eliminada permanentemente

### 5. Usar el Panel de Control (Sidebar)

En la barra lateral derecha puedes:
- Ver el conteo de tareas pendientes y completadas
- Filtrar tareas por estado (Todas, Pendientes, Completadas)
- Ver el progreso general de tareas completadas

## 🐛 Solución de Problemas

### La aplicación no inicia

**Problema:** Error `ModuleNotFoundError: No module named 'streamlit'`

**Solución:** Asegúrate de haber activado el entorno virtual e instalado las dependencias:

```bash
source venv/bin/activate  # En Linux/macOS
pip install -r requirements.txt
```

### La base de datos se reinicia

**Problema:** Las tareas desaparecen al reiniciar la app

**Solución:** Verifica que el archivo `tareas.db` existe en el directorio del proyecto. Si fue eliminado accidentalmente, se recreará automáticamente la próxima vez que ejecutes la app.

### Problemas de permisos en Linux/macOS

**Problema:** `Permission denied` al activar el entorno virtual

**Solución:**

```bash
chmod +x venv/bin/activate
source venv/bin/activate
```

## 📝 Notas Adicionales

- Los datos se guardan permanentemente en `tareas.db`
- La aplicación es responsiva y se adapta a diferentes tamaños de pantalla
- Los mensajes de éxito/error aparecen como notificaciones discretas (Toast)
- Las tareas se muestran ordenadas por fecha de creación (más recientes primero)

## 🤝 Contribuciones

Si encuentras bugs o tienes sugerencias de mejora, siéntete libre de abrir un issue o hacer un pull request.

## 📄 Licencia

Este proyecto está disponible bajo la licencia MIT. Consulta el archivo `LICENSE` para más detalles.

---

**Última actualización:** Diciembre 2024  
**Versión:** 1.0.0