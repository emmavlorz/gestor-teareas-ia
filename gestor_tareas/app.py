import streamlit as st
from database import (
    inicializar_db,
    agregar_tarea,
    obtener_tareas,
    marcar_como_completada,
    eliminar_tarea,
    actualizar_tarea,
)


def add_task_cb() -> None:
    """Agrega una tarea."""
    texto = (st.session_state.get("new_task", "") or "").strip()
    if not texto:
        st.toast("⚠️ Ingrese texto para la tarea.", icon="⚠️")
        return
    agregar_tarea(texto)
    st.toast("✅ Tarea agregada correctamente.", icon="✅")


def complete_task_cb(tarea_id: int) -> None:
    """Marca una tarea como completada."""
    marcar_como_completada(tarea_id)
    st.toast("✅ Tarea marcada como completada.", icon="✅")


def delete_task_cb(tarea_id: int) -> None:
    """Elimina una tarea."""
    eliminado = eliminar_tarea(tarea_id)
    if eliminado:
        st.toast("🗑️ Tarea eliminada.", icon="✅")
    else:
        st.toast("⚠️ No se pudo eliminar la tarea.", icon="⚠️")


def edit_task_cb(tarea_id: int) -> None:
    """Establece el ID de la tarea a editar."""
    st.session_state["edit_id"] = tarea_id


def save_edit_cb() -> None:
    """Guarda los cambios de la tarea editada."""
    nuevo_texto = (st.session_state.get("edit_text", "") or "").strip()
    if not nuevo_texto:
        st.toast("⚠️ El texto de la tarea no puede estar vacío.", icon="⚠️")
        return
    
    tarea_id = st.session_state.get("edit_id")
    actualizado = actualizar_tarea(tarea_id, nuevo_texto)
    
    if actualizado:
        st.toast("✅ Tarea actualizada correctamente.", icon="✅")
        st.session_state["edit_id"] = None
        st.session_state["edit_text"] = ""
    else:
        st.toast("⚠️ No se pudo actualizar la tarea.", icon="⚠️")


def cancel_edit_cb() -> None:
    """Cancela la edición de la tarea."""
    st.session_state["edit_id"] = None
    st.session_state["edit_text"] = ""


def render_task_row(tarea: dict, is_completed: bool = False) -> None:
    """Renderiza una fila de tarea con columnas ajustadas."""
    if is_completed:
        cols = st.columns([0.7, 0.15], gap="medium")
        with cols[0]:
            st.write(f"~~**{tarea['tarea']}**~~")
            st.caption(f"📅 {tarea['fecha_creacion']}")
        with cols[1]:
            st.button("🗑️ Eliminar", key=f"delete_c_{tarea['id']}", on_click=delete_task_cb, args=(tarea["id"],))
    else:
        cols = st.columns([0.55, 0.15, 0.15, 0.15], gap="medium")
        with cols[0]:
            st.write(f"**{tarea['tarea']}**")
            st.caption(f"📅 {tarea['fecha_creacion']}")
        with cols[1]:
            st.button("✏️ Editar", key=f"edit_{tarea['id']}", on_click=edit_task_cb, args=(tarea["id"],))
        with cols[2]:
            st.button("✅ Completar", key=f"complete_{tarea['id']}", on_click=complete_task_cb, args=(tarea["id"],))
        with cols[3]:
            st.button("🗑️ Eliminar", key=f"delete_p_{tarea['id']}", on_click=delete_task_cb, args=(tarea["id"],))


def main() -> None:
    inicializar_db()

    st.set_page_config(page_title="Gestor de Tareas", layout="wide")
    st.title("📋 Gestor de Tareas con Streamlit & SQLite")

    # Inicializar session_state para edición
    if "edit_id" not in st.session_state:
        st.session_state["edit_id"] = None
    if "edit_text" not in st.session_state:
        st.session_state["edit_text"] = ""

    # Obtener tareas
    tareas = obtener_tareas()
    pendientes = [t for t in tareas if t["estado"] == "Pendiente"]
    completadas = [t for t in tareas if t["estado"] == "Completada"]

    # Formulario de edición (aparece si hay una tarea en edición)
    if st.session_state["edit_id"] is not None:
        tarea_editando = next((t for t in tareas if t["id"] == st.session_state["edit_id"]), None)
        
        if tarea_editando:
            st.warning("✏️ Estás editando una tarea")
            st.divider()
            
            with st.form(key="form_editar", clear_on_submit=False):
                st.text_input(
                    "Editar tarea",
                    value=tarea_editando["tarea"],
                    key="edit_text",
                    placeholder="Edita el texto de la tarea..."
                )
                
                col1, col2 = st.columns(2)
                with col1:
                    st.form_submit_button("💾 Guardar Cambios", on_click=save_edit_cb)
                with col2:
                    st.form_submit_button("❌ Cancelar Edición", on_click=cancel_edit_cb)
            
            st.divider()
            return  # No mostrar la lista mientras se edita

    # Sidebar - Métricas y Filtros
    with st.sidebar:
        st.header("📊 Panel de Control")
        
        # Métricas
        col1, col2 = st.columns(2)
        with col1:
            st.metric("⏳ Pendientes", len(pendientes), delta=None)
        with col2:
            st.metric("✨ Completadas", len(completadas), delta=None)
        
        st.divider()
        
        # Filtro
        st.subheader("🔍 Filtrar Tareas")
        filtro = st.selectbox(
            "Mostrar:",
            options=["Todas", "Pendientes", "Completadas"],
            key="filtro_tareas"
        )
        
        st.divider()
        
        # Información adicional
        st.subheader("📈 Resumen")
        st.write(f"**Total de tareas:** {len(tareas)}")
        if len(tareas) > 0:
            porcentaje_completadas = (len(completadas) / len(tareas)) * 100
            st.progress(porcentaje_completadas / 100, text=f"{porcentaje_completadas:.0f}% completadas")

    # Formulario para agregar tarea
    with st.form(key="form_agregar", clear_on_submit=True):
        st.text_input("Ingrese una nueva tarea", key="new_task", placeholder="Ej: Comprar leche...")
        st.form_submit_button("➕ Agregar Tarea", on_click=add_task_cb)

    st.divider()

    # Lógica de filtrado
    if filtro == "Todas":
        tareas_mostrar = tareas
        mostrar_pendientes = True
        mostrar_completadas = True
    elif filtro == "Pendientes":
        tareas_mostrar = pendientes
        mostrar_pendientes = True
        mostrar_completadas = False
    else:  # Completadas
        tareas_mostrar = completadas
        mostrar_pendientes = False
        mostrar_completadas = True

    # Sección de Tareas Pendientes
    if mostrar_pendientes:
        st.subheader("⏳ Tareas Pendientes")
        if not pendientes:
            st.info("✨ No hay tareas pendientes. ¡Buen trabajo!")
        else:
            for idx, tarea in enumerate(pendientes):
                render_task_row(tarea, is_completed=False)
                if idx < len(pendientes) - 1:
                    st.divider()

    # Divisor entre secciones
    if mostrar_pendientes and mostrar_completadas:
        st.divider()

    # Sección de Tareas Completadas
    if mostrar_completadas:
        st.subheader("✨ Tareas Completadas")
        if not completadas:
            st.info("📌 No hay tareas completadas aún.")
        else:
            for idx, tarea in enumerate(completadas):
                render_task_row(tarea, is_completed=True)
                if idx < len(completadas) - 1:
                    st.divider()

    # Mensaje cuando no hay tareas según el filtro
    if not tareas_mostrar and filtro != "Todas":
        st.info(f"📌 No hay tareas {filtro.lower()}.")


if __name__ == "__main__":
    main()
