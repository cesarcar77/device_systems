# app/schemas/device_schema.py
from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

# Lo que se recibe cuando se crea un dispositivo
class DeviceCreate(BaseModel):
    name: str
    serial_number: str
    device_type: str
    brand: Optional[str] = None

# Lo que se recibe cuando se edita un dispositivo (todo es opcional)
class DeviceUpdate(BaseModel):
    name: Optional[str] = None
    serial_number: Optional[str] = None
    device_type: Optional[str] = None
    brand: Optional[str] = None
    is_available: Optional[bool] = None

# Lo que la API devuelve al cliente
class DeviceResponse(BaseModel):
    id: int
    name: str
    serial_number: str
    device_type: str
    brand: Optional[str] = None
    is_available: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)