# app/schemas/user_schema.py
from pydantic import BaseModel, EmailStr, Field, field_validator
from datetime import datetime
from typing import Optional

# 1. Esquema base con campos comunes
class UserBase(BaseModel):
    name: str = Field(..., min_length=3, description="Nombre del usuario (mínimo 3 caracteres)")
    email: EmailStr = Field(..., description="Correo electrónico válido")
    role: str = Field(..., description="Rol: admin, support o user")

    # Validación para que solo acepte los roles permitidos
    @field_validator('role')
    @classmethod
    def validar_rol(cls, v: str) -> str:
        roles_permitidos = ['admin', 'support', 'user']
        if v.lower() not in roles_permitidos:
            raise ValueError("El rol debe ser 'admin', 'support' o 'user'")
        return v.lower()

# 2. Esquema para CREAR un usuario (POST)
class UserCreate(UserBase):
    pass

# 3. Esquema para ACTUALIZACIÓN COMPLETA (PUT)
class UserUpdate(UserBase):
    is_active: bool = Field(default=True)

# 4. Esquema para ACTUALIZACIÓN PARCIAL (PATCH)
class UserPatch(BaseModel):
    name: Optional[str] = Field(None, min_length=3)
    email: Optional[EmailStr] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None

    @field_validator('role')
    @classmethod
    def validar_rol_opcional(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            roles_permitidos = ['admin', 'support', 'user']
            if v.lower() not in roles_permitidos:
                raise ValueError("El rol debe ser 'admin', 'support' o 'user'")
            return v.lower()
        return v

# 5. Esquema para las RESPUESTAS de la API (Lo que ve el usuario)
class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    # Indispensable en Pydantic v2 para que pueda leer modelos de SQLAlchemy
    class Config:
        from_attributes = True