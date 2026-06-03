from pydantic import BaseModel, EmailStr, Field
from typing import Literal, Optional

# Esquema para la creación (POST) y actualización completa (PUT)
class UserCreate(BaseModel):
    id: int
    name: str = Field(..., min_length=3, description="El nombre debe tener mínimo 3 caracteres")
    email: EmailStr = Field(..., description="Debe ser un correo con formato válido")
    role: Literal["admin", "support", "user"] = Field(..., description="Roles permitidos")
    is_active: bool = True

# Esquema para actualización parcial (PATCH) - Todo es opcional
class UserUpdatePartial(BaseModel):
    name: Optional[str] = Field(None, min_length=3)
    email: Optional[EmailStr] = None
    role: Optional[Literal["admin", "support", "user"]] = None
    is_active: Optional[bool] = None

# Esquema de respuesta (Response Model)
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    is_active: bool

    class Config:
        from_attributes = True