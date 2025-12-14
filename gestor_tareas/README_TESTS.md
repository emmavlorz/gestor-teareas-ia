# Instrucciones de Ejecución del Entorno de Pruebas (Actividad 2)

Este documento explica cómo instalar y ejecutar las pruebas automatizadas del proyecto.

## 1. Pre-requisitos
- Python 3.x instalado.
- Entorno virtual activado (ej. `source .venv/bin/activate` o `source venv/bin/activate`).

## 2. Instalación de dependencias
Instalar las dependencias (producción + pruebas) usando el `requirements.txt` del proyecto:

```bash
pip install -r requirements.txt
```

Archivo de dependencias: [requirements.txt](requirements.txt)

## 3. Comando de ejecución y verificación
Para ejecutar todos los tests (modo detallado), medir cobertura sobre todo el proyecto y generar reporte HTML:

```bash
pytest tests/test_app.py -v --cov=. --cov-report=term-missing --cov-report=html
```

- `-v` : verbose — muestra el nombre de cada test.  
- `--cov=.` : mide cobertura en todo el proyecto.  
- `--cov-report=term-missing` : muestra en terminal las líneas no cubiertas.  
- `--cov-report=html` : genera reporte HTML en `htmlcov/`.

## 4. Ubicación de resultados y artefactos
- Código principal de la aplicación: [app.py](app.py)  
- Módulo de acceso a datos (SQLite): [database.py](database.py)  
- Pruebas (archivo principal de tests): [tests/test_app.py](tests/test_app.py)  
- Reporte de cobertura HTML: `htmlcov/index.html` (abrir en navegador) — enlace: [htmlcov/index.html](htmlcov/index.html)  
- Archivo de cobertura binaria (internal): `.coverage`

## 5. Notas rápidas
- Cada test utiliza una base de datos SQLite en memoria aislada; las pruebas no modifican `tareas.db`.
- Si necesitas regenerar el reporte HTML, vuelve a ejecutar el comando de la sección 3.
- Para ejecutar un test específico:
```bash
pytest tests/test_app.py::TestAgregarTarea::test_crear_tarea_simple -v
```

Fin del documento.