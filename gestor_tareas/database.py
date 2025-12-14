import sqlite3
from typing import List, Dict

DB_PATH = "tareas.db"


def inicializar_db() -> None:
    """Crea la base de datos y la tabla `tareas` si no existe."""
    # Usar uri=True permite usar URIs como file:memdb?mode=memory&cache=shared
    with sqlite3.connect(DB_PATH, uri=True) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tareas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tarea TEXT NOT NULL,
                estado TEXT NOT NULL DEFAULT 'Pendiente',
                fecha_creacion TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
            )
            """
        )


def agregar_tarea(tarea: str) -> int:
    """Inserta una nueva tarea. Devuelve el id insertado."""
    with sqlite3.connect(DB_PATH, uri=True) as conn:
        cur = conn.cursor()
        try:
            cur.execute("INSERT INTO tareas (tarea) VALUES (?)", (tarea,))
            return cur.lastrowid
        finally:
            cur.close()


def obtener_tareas() -> List[Dict]:
    """Devuelve todas las tareas como una lista de diccionarios."""
    with sqlite3.connect(DB_PATH, uri=True) as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()
        try:
            # Ordenar por fecha de creación descendente y por id descendente como fallback
            cur.execute(
                "SELECT id, tarea, estado, fecha_creacion FROM tareas "
                "ORDER BY fecha_creacion DESC, id DESC"
            )
            rows = cur.fetchall()
            return [dict(row) for row in rows]
        finally:
            cur.close()


def marcar_como_completada(tarea_id: int) -> bool:
    """Marca la tarea con id `tarea_id` como 'Completada'. Devuelve True si se actualizó alguna fila."""
    with sqlite3.connect(DB_PATH, uri=True) as conn:
        cur = conn.cursor()
        try:
            cur.execute("UPDATE tareas SET estado = 'Completada' WHERE id = ?", (tarea_id,))
            return cur.rowcount > 0
        finally:
            cur.close()


def eliminar_tarea(tarea_id: int) -> bool:
    """Elimina la tarea con id `tarea_id`. Devuelve True si se eliminó alguna fila."""
    with sqlite3.connect(DB_PATH, uri=True) as conn:
        cur = conn.cursor()
        try:
            cur.execute("DELETE FROM tareas WHERE id = ?", (tarea_id,))
            return cur.rowcount > 0
        finally:
            cur.close()


def actualizar_tarea(tarea_id: int, nuevo_texto: str) -> bool:
    """Actualiza el texto de una tarea. Devuelve True si se actualizó alguna fila."""
    with sqlite3.connect(DB_PATH, uri=True) as conn:
        cur = conn.cursor()
        try:
            cur.execute("UPDATE tareas SET tarea = ? WHERE id = ?", (nuevo_texto, tarea_id))
            return cur.rowcount > 0
        finally:
            cur.close()
