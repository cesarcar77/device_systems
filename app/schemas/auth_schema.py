# app/schemas/auth_schema.py
from pydantic import BaseModel, EmailStr, Field, ConfigDict, field_validator
from typing import Optional

# 1. Esquema para Registro de Usuario
class UserRegister(BaseModel):
    name: str = Field(..., min_length=2, description="Nombre completo del usuario")
    email: EmailStr = Field(..., description="Correo electrónico único institucional")
    password: str = Field(..., description="Contraseña de acceso")
    role: Optional[str] = Field("user", description="Rol del usuario (admin, support, user)")

    # Validación avanzada obligatoria de contraseña (Fase 6)
    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError('La contraseña debe tener mínimo 8 caracteres')
        if not any(c.isupper() for c in v):
            raise ValueError('La contraseña debe contener al menos una letra mayúscula')
        if not any(c.islower() for c in v):
            raise ValueError('La contraseña debe contener al menos una letra minúscula')
        if not any(c.isdigit() for c in v):
            raise ValueError('La contraseña debe contener al menos un número')
        if ' ' in v:
            raise ValueError('La contraseña no puede contener espacios en blanco')
        return v

    # Validación para limitar los roles permitidos
    @field_validator('role')
    @classmethod
    def validate_role(cls, v: str) -> str:
        allowed_roles = ['admin', 'support', 'user']
        if v not in allowed_roles:
            raise ValueError(f'Rol no permitido. Debe ser uno de: {", ".join(allowed_roles)}')
        return v

# 2. Esquema para Login de Usuario
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# 3. Esquema para el Retorno del Token JWT (Fase 7)
class Token(BaseModel):
    access_token: str
    token_type: str

# 4. Esquema para los Datos Internos del Token decodificado
class TokenData(BaseModel):
    email: Optional[str] = None
    role: Optional[str] = None