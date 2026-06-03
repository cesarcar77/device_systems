from fastapi import HTTPException, Path, Response
from app.data.users_db import db_users

# Cabeceras globales requeridas
def verify_api_headers(response: Response):
    response.headers["X-App-Name"] = "device_systems"
    response.headers["X-API-Version"] = "2.0.0"

# Dependencia para buscar un usuario por ID o lanzar 404
def get_user_or_404(user_id: int = Path(..., description="ID del usuario a consultar")):
    usuario = next((u for u in db_users if u["id"] == user_id), None)
    if not usuario:
        raise HTTPException(
            status_code=404, 
            detail={"error": True, "message": "Usuario no encontrado", "status_code": 404}
        )
    return usuario