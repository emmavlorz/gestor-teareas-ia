import pytest
import sqlite3
from typing import Generator
import sys
from pathlib import Path
import uuid

# Agregar el directorio padre al path para importar módulos
sys.path.insert(0, str(Path(__file__).parent.parent))

import database
from database import (
    inicializar_db,
    agregar_tarea,
    obtener_tareas,
    marcar_como_completada,
    eliminar_tarea,
    actualizar_tarea,
)


@pytest.fixture
def temp_db(monkeypatch) -> Generator[None, None, None]:
    """
    Fixture que crea una base de datos temporal en memoria para pruebas.

    Usa una URI de memoria única por test (UUID) con cache=shared para que todas
    las conexiones del módulo `database` apunten a la misma BD en memoria DURANTE
    ese test. Así cada test tiene su propio DB aislado.
    """
    original_db_path = database.DB_PATH

    # Generar URI única por test
    uid = uuid.uuid4().hex
    shared_mem_uri = f"file:memdb_{uid}?mode=memory&cache=shared"

    # Patchear DB_PATH antes de inicializar
    monkeypatch.setattr(database, "DB_PATH", shared_mem_uri)

    # Inicializar esquema en la BD en memoria única
    inicializar_db()

    yield

    # Restaurar ruta original
    monkeypatch.setattr(database, "DB_PATH", original_db_path)


class TestAgregarTarea:
    """Suite de pruebas para la función agregar_tarea()."""
    
    def test_crear_tarea_simple(self, temp_db) -> None:
        texto_tarea = "Comprar leche"
        tarea_id = agregar_tarea(texto_tarea)
        tareas = obtener_tareas()
        assert tarea_id is not None
        assert tarea_id > 0
        assert len(tareas) == 1
        assert tareas[0]["tarea"] == texto_tarea
        assert tareas[0]["estado"] == "Pendiente"
        assert tareas[0]["id"] == tarea_id

    def test_crear_multiples_tareas(self, temp_db) -> None:
        tareas_data = ["Comprar leche", "Hacer ejercicio", "Limpiar casa"]
        ids = [agregar_tarea(texto) for texto in tareas_data]
        tareas = obtener_tareas()
        assert len(tareas) == 3
        assert len(set(ids)) == 3
        assert all(ids)
        tareas_textos = [t["tarea"] for t in tareas]
        assert tareas_textos == list(reversed(tareas_data))

    def test_crear_tarea_con_texto_largo(self, temp_db) -> None:
        texto_largo = "A" * 1000
        tarea_id = agregar_tarea(texto_largo)
        tareas = obtener_tareas()
        assert len(tareas) == 1
        assert tareas[0]["tarea"] == texto_largo
        assert len(tareas[0]["tarea"]) == 1000

    def test_crear_tarea_con_caracteres_especiales(self, temp_db) -> None:
        texto_especial = "Tarea con 'comillas' y \"comillas dobles\" 🎉 ñ á é"
        tarea_id = agregar_tarea(texto_especial)
        tareas = obtener_tareas()
        assert len(tareas) == 1
        assert tareas[0]["tarea"] == texto_especial


class TestMarcarCompletada:
    def test_marcar_completada_cambio_estado(self, temp_db) -> None:
        tarea_id = agregar_tarea("Tarea test")
        resultado = marcar_como_completada(tarea_id)
        tareas = obtener_tareas()
        assert resultado is True
        assert len(tareas) == 1
        assert tareas[0]["estado"] == "Completada"
        assert tareas[0]["id"] == tarea_id

    def test_marcar_completada_tarea_inexistente(self, temp_db) -> None:
        resultado = marcar_como_completada(999)
        tareas = obtener_tareas()
        assert resultado is False
        assert len(tareas) == 0

    def test_marcar_completada_ya_completada(self, temp_db) -> None:
        tarea_id = agregar_tarea("Tarea test")
        marcar_como_completada(tarea_id)
        resultado = marcar_como_completada(tarea_id)
        tareas = obtener_tareas()
        assert resultado is True
        assert tareas[0]["estado"] == "Completada"

    def test_marcar_completada_no_afecta_otras(self, temp_db) -> None:
        id1 = agregar_tarea("Tarea 1")
        id2 = agregar_tarea("Tarea 2")
        marcar_como_completada(id1)
        tareas = obtener_tareas()
        assert len(tareas) == 2
        tarea1 = next(t for t in tareas if t["id"] == id1)
        tarea2 = next(t for t in tareas if t["id"] == id2)
        assert tarea1["estado"] == "Completada"
        assert tarea2["estado"] == "Pendiente"


class TestEditarTarea:
    def test_editar_tarea_texto_actualizado(self, temp_db) -> None:
        tarea_id = agregar_tarea("Texto original")
        nuevo_texto = "Texto actualizado"
        resultado = actualizar_tarea(tarea_id, nuevo_texto)
        tareas = obtener_tareas()
        assert resultado is True
        assert len(tareas) == 1
        assert tareas[0]["tarea"] == nuevo_texto
        assert tareas[0]["id"] == tarea_id

    def test_editar_tarea_preserva_estado(self, temp_db) -> None:
        tarea_id = agregar_tarea("Tarea original")
        marcar_como_completada(tarea_id)
        actualizar_tarea(tarea_id, "Texto nuevo")
        tareas = obtener_tareas()
        assert tareas[0]["estado"] == "Completada"
        assert tareas[0]["tarea"] == "Texto nuevo"

    def test_editar_tarea_inexistente(self, temp_db) -> None:
        resultado = actualizar_tarea(999, "Nuevo texto")
        tareas = obtener_tareas()
        assert resultado is False
        assert len(tareas) == 0

    def test_editar_tarea_texto_vacio(self, temp_db) -> None:
        tarea_id = agregar_tarea("Tarea original")
        resultado = actualizar_tarea(tarea_id, "")
        tareas = obtener_tareas()
        assert resultado is True
        assert tareas[0]["tarea"] == ""

    def test_editar_tarea_no_afecta_otras(self, temp_db) -> None:
        id1 = agregar_tarea("Tarea 1")
        id2 = agregar_tarea("Tarea 2")
        actualizar_tarea(id1, "Tarea 1 modificada")
        tareas = obtener_tareas()
        tarea1 = next(t for t in tareas if t["id"] == id1)
        tarea2 = next(t for t in tareas if t["id"] == id2)
        assert tarea1["tarea"] == "Tarea 1 modificada"
        assert tarea2["tarea"] == "Tarea 2"


class TestEliminarTarea:
    def test_eliminar_tarea_desaparece(self, temp_db) -> None:
        tarea_id = agregar_tarea("Tarea a eliminar")
        resultado = eliminar_tarea(tarea_id)
        tareas = obtener_tareas()
        assert resultado is True
        assert len(tareas) == 0

    def test_eliminar_tarea_inexistente(self, temp_db) -> None:
        resultado = eliminar_tarea(999)
        tareas = obtener_tareas()
        assert resultado is False
        assert len(tareas) == 0

    def test_eliminar_tarea_no_afecta_otras(self, temp_db) -> None:
        id1 = agregar_tarea("Tarea 1")
        id2 = agregar_tarea("Tarea 2")
        id3 = agregar_tarea("Tarea 3")
        resultado = eliminar_tarea(id2)
        tareas = obtener_tareas()
        assert resultado is True
        assert len(tareas) == 2
        ids_restantes = {t["id"] for t in tareas}
        assert id1 in ids_restantes
        assert id2 not in ids_restantes
        assert id3 in ids_restantes

    def test_eliminar_tarea_completada_e_pendiente(self, temp_db) -> None:
        id1 = agregar_tarea("Pendiente")
        id2 = agregar_tarea("Completada")
        marcar_como_completada(id2)
        resultado1 = eliminar_tarea(id1)
        resultado2 = eliminar_tarea(id2)
        tareas = obtener_tareas()
        assert resultado1 is True
        assert resultado2 is True
        assert len(tareas) == 0


class TestIntegracion:
    def test_flujo_completo_crear_completar_eliminar(self, temp_db) -> None:
        tarea_id = agregar_tarea("Tarea del flujo")
        tareas = obtener_tareas()
        assert len(tareas) == 1 and tareas[0]["estado"] == "Pendiente"
        marcar_como_completada(tarea_id)
        tareas = obtener_tareas()
        assert tareas[0]["estado"] == "Completada"
        eliminar_tarea(tarea_id)
        tareas = obtener_tareas()
        assert len(tareas) == 0

    def test_flujo_crear_editar_completar(self, temp_db) -> None:
        tarea_id = agregar_tarea("Tarea original")
        actualizar_tarea(tarea_id, "Tarea editada")
        tareas = obtener_tareas()
        assert tareas[0]["tarea"] == "Tarea editada"
        marcar_como_completada(tarea_id)
        tareas = obtener_tareas()
        assert tareas[0]["estado"] == "Completada"
        assert tareas[0]["tarea"] == "Tarea editada"

    def test_multiples_tareas_operaciones_mixtas(self, temp_db) -> None:
        ids = [agregar_tarea(f"Tarea {i}") for i in range(1, 6)]
        assert len(obtener_tareas()) == 5
        marcar_como_completada(ids[1])
        marcar_como_completada(ids[3])
        actualizar_tarea(ids[0], "Tarea 1 modificada")
        eliminar_tarea(ids[2])
        tareas = obtener_tareas()
        assert len(tareas) == 4
        pendientes = [t for t in tareas if t["estado"] == "Pendiente"]
        completadas = [t for t in tareas if t["estado"] == "Completada"]
        assert len(pendientes) == 2
        assert len(completadas) == 2