from fastapi import FastAPI

app = FastAPI()

# Endpoint Hello World
@app.get("/")
def hello_world():
    return {"message": "Hello World"}

# Endpoint adicional simple
@app.get("/saludo/{nombre}")
def saludo_personalizado(nombre: str):
    return {"message": f"Hola, {nombre}!"}
