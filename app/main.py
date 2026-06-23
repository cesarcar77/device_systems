# app/main.py
from fastapi import FastAPI
from app.database.connection import engine, Base
from app.routes import user_routes
from app.routes.device_routes import router as device_router
from app.routes.loan_routes import router as loan_router

# Crear las tablas en la base de datos SQLite de forma automática
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Device Systems API",
    description="API REST para la gestión de usuarios con persistencia en base de datos utilizando SQLAlchemy y SQLite.",
    version="2.0.0"
)

# Registrar las rutas del recurso users
app.include_router(user_routes.router)
app.include_router(device_router)
app.include_router(loan_router)

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Bienvenido a la API de Device Systems con SQLAlchemy"}