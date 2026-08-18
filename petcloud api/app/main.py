from fastapi import FastAPI
from app.routers import telemetria, inventario, tarifas

# Inicializamos la API
app = FastAPI(
    title="PetCloud-Connect API",
    description="API basada en la Teoría General de Sistemas (TGS)",
    version="1.0.0"
)

# Conectamos los subsistemas (routers) que te pasó Albery
app.include_router(telemetria.router)
app.include_router(inventario.router)
app.include_router(tarifas.router)

# Ruta base de prueba
@app.get("/")
def home():
    return {"status": "Frontera de PetCloud-Connect Activa y en Homeostasis"}