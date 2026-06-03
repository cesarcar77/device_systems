from fastapi import FastAPI
from app.routes.user_routes import router as user_router

app = FastAPI(
    title="device_systems API",
    description="API REST avanzada para la gestión de usuarios del sistema device_systems, implementando patrones profesionales de inyección de dependencias y arquitectura limpia por capas.",
    version="2.0.0",
    contact={
        "name": "Cesar - Aprendiz SENA",
    }
)

# Incluir rutas modulares
app.include_router(user_router)

@app.get("/", tags=["General"])
def inicio():
    return {"mensaje": "Evolución de device_systems activa. Dirígete a /docs o /redoc para pruebas."}