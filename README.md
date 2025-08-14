# Demo: FastAPI + PyTest + Jenkins + Docker

Pequeña app en **Python (FastAPI)** con 4 tests para que Jenkins los ejecute.
Incluye `Dockerfile` y `Jenkinsfile` adaptados.

## Ejecutar localmente
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
Abrir: http://localhost:8000/health

## Ejecutar tests
```bash
pytest -q --junitxml=reports/junit.xml
```

## Construir imagen Docker
```bash
docker build -t fastapi-demo:dev .
docker run -p 8000:8000 fastapi-demo:dev
```

## Jenkins (Declarative Pipeline)
El `Jenkinsfile` usa un **agente Docker con Python 3.12** para correr los tests,
publica el reporte JUnit y luego construye la imagen Docker en el nodo.
Ajusta el label del nodo de Docker si es necesario.
