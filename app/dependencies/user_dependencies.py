# app/dependencies/database_dependency.py
from app.database.connection import SessionLocal

def get_db():
    db = SessionLocal()
    try:
        yield db  # Proporciona la sesión al endpoint que la necesite
    finally:
        db.close()  # Cierra la conexión al terminar, evitando fugas de memoria