from fastapi import HTTPException
from app.data.users_db import db_users
from app.schemas.user_schema import UserCreate, UserUpdatePartial

class UserService:
    
    @staticmethod
    def get_all(role: str = None, is_active: bool = None):
        usuarios = db_users
        if role:
            usuarios = [u for u in usuarios if u["role"] == role]
        if is_active is not None:
            usuarios = [u for u in usuarios if u["is_active"] == is_active]
        return usuarios

    @staticmethod
    def create(user_data: UserCreate):
        # Validar correo duplicado
        if any(u["email"] == user_data.email for u in db_users):
            raise HTTPException(status_code=400, detail="El correo electrónico ya está registrado")
        
        # Validar ID duplicado
        if any(u["id"] == user_data.id for u in db_users):
            raise HTTPException(status_code=400, detail="El ID de usuario ya existe")

        nuevo_usuario = user_data.model_dump()
        db_users.append(nuevo_usuario)
        return nuevo_usuario

    @staticmethod
    def update_complete(usuario_existente: dict, user_data: UserCreate):
        # Validar si el nuevo correo colisiona con otro usuario distinto
        if any(u["email"] == user_data.email and u["id"] != usuario_existente["id"] for u in db_users):
            raise HTTPException(status_code=400, detail="El correo electrónico ya está en uso por otro usuario")

        usuario_existente.update(user_data.model_dump())
        return usuario_existente

    @staticmethod
    def update_partial(usuario_existente: dict, user_data: UserUpdatePartial):
        # Fase 3: Lanzar 400 Bad Request si el cuerpo viene completamente vacío
        datos_actualizar = user_data.model_dump(exclude_unset=True)
        if not datos_actualizar:
            raise HTTPException(status_code=400, detail="Debe proporcionar al menos un campo para actualizar")

        if "email" in datos_actualizar:
            if any(u["email"] == datos_actualizar["email"] and u["id"] != usuario_existente["id"] for u in db_users):
                raise HTTPException(status_code=400, detail="El correo electrónico ya está en uso por otro usuario")

        usuario_existente.update(datos_actualizar)
        return usuario_existente

    @staticmethod
    def delete(usuario_existente: dict):
        db_users.remove(usuario_existente)
        return {"error": False, "message": "Usuario eliminado correctamente", "status_code": 200}