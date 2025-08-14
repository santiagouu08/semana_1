# API Básica con FastAPI

Este proyecto es una API simple desarrollada con **FastAPI** que incluye un endpoint `Hello World` y un endpoint adicional para saludar con un nombre personalizado.

##  Requisitos
- Python 3.8 o superior
- FastAPI
- Uvicorn

##  Instalación y ejecución

```bash
# 1️ Clonar el repositorio
git clone https://github.com/TU_USUARIO/api_basica.git
cd api_basica

# 2️ Crear entorno virtual
python -m venv venv

# 3️ Activar entorno virtual
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# 4️ Instalar dependencias
pip install -r requirements.txt

# 5️ Ejecutar la aplicación
uvicorn main:app --reload
