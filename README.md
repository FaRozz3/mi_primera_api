# PetCare API 🐾

API REST para gestión de clínicas veterinarias construida con **FastAPI** y **SQLAlchemy**.

## Características
- 🔐 Autenticación con JWT (Tokens de seguridad).
- 🗄️ Base de datos relacional (SQLite).
- 📂 Arquitectura modular por carpetas.
- 📖 Documentación interactiva con Swagger.

## Instalación
1. Clonar el repo: `git clone ...`
2. Crear entorno virtual: `python -m venv venv`
3. Instalar dependencias: `pip install -r requirements.txt`
4. Poblar base de datos: `python seed.py`
5. Correr: `uvicorn main:app --reload`
6. Probar en: http://localhost:8000/docs o la dirección que te indique el terminal