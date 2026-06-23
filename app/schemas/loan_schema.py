# app/schemas/loan_schema.py
from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional
from app.schemas.device_schema import DeviceResponse

# Esquema intermedio recortado de usuario para mostrar dentro del préstamo
class UserMinResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str
    
    model_config = ConfigDict(from_attributes=True)

# Lo que se recibe para crear un préstamo
class LoanCreate(BaseModel):
    user_id: int
    device_id: int

# Lo que la API devuelve para un préstamo simple
class LoanResponse(BaseModel):
    id: int
    user_id: int
    device_id: int
    loan_date: datetime
    return_date: Optional[datetime] = None
    status: str

    model_config = ConfigDict(from_attributes=True)

# REQUISITO FASE 7: JSON anidado con Joins de Usuario y Dispositivo
class LoanDetailResponse(BaseModel):
    loan_id: int
    status: str
    loan_date: datetime
    return_date: Optional[datetime] = None
    user: UserMinResponse
    device: DeviceResponse

    model_config = ConfigDict(from_attributes=True)