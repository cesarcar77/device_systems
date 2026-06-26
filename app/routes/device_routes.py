# app/routes/device_routes.py
from app.dependencies.auth_dependency import RoleChecker
from app.models.user_model import UserModel
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas.device_schema import DeviceCreate, DeviceResponse, DeviceUpdate
from app.services.device_service import DeviceService
from app.dependencies.database_dependency import get_db # Asegúrate de que este sea el nombre de tu generador de sesión

router = APIRouter(
    prefix="/devices",
    tags=["Devices"] # Fase 12: Organizado por tags
)

@router.post("/", response_model=DeviceResponse, status_code=status.HTTP_201_CREATED, summary="Crear un nuevo dispositivo")
def create_device(device: DeviceCreate, db: Session = Depends(get_db)):
    """
    Registra un equipo tecnológico en el sistema asegurando que el número de serie sea único.
    """
    return DeviceService.create(db, device)

@router.get("/", response_model=List[DeviceResponse], status_code=status.HTTP_200_OK, summary="Listar y filtrar dispositivos")
def get_devices(
    device_type: Optional[str] = Query(None, description="Filtrar por tipo de dispositivo (ej: laptop)"),
    is_available: Optional[bool] = Query(None, description="Filtrar por disponibilidad"),
    brand: Optional[str] = Query(None, description="Filtrar por marca"),
    search: Optional[str] = Query(None, description="Buscar por nombre o número de serie"),
    db: Session = Depends(get_db)
):
    return DeviceService.get_all(db, device_type, is_available, brand, search)

@router.get("/{device_id}", response_model=DeviceResponse, status_code=status.HTTP_200_OK, summary="Obtener dispositivo por ID")
def get_device(device_id: int, db: Session = Depends(get_db)):
    return DeviceService.get_by_id(db, device_id)

@router.put("/{device_id}", response_model=DeviceResponse, status_code=status.HTTP_200_OK, summary="Actualizar dispositivo por completo")
def update_device(device_id: int, device: DeviceUpdate, db: Session = Depends(get_db)):
    return DeviceService.update(db, device_id, device)

@router.delete("/{device_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar un dispositivo")
def delete_device(device_id: int, db: Session = Depends(get_db)):
    DeviceService.delete(db, device_id)
    return None

# Instancias de los validadores de roles
require_admin_or_support = RoleChecker(["admin", "support"])
require_admin_only = RoleChecker(["admin"])

# PROTEGIDO: Solo Admin o Support pueden crear equipos
@router.post("/", response_model=DeviceResponse, status_code=status.HTTP_201_CREATED, summary="Crear un nuevo dispositivo")
def create_device(device: DeviceCreate, db: Session = Depends(get_db), allowed_user: UserModel = Depends(require_admin_or_support)):
    return DeviceService.create(db, device)

@router.get("/", response_model=List[DeviceResponse], summary="Listar y filtrar dispositivos")
def get_devices(db: Session = Depends(get_db)):
    return DeviceService.get_all(db)

@router.get("/{device_id}", response_model=DeviceResponse, summary="Obtener dispositivo por ID")
def get_device_by_id(device_id: int, db: Session = Depends(get_db)):
    return DeviceService.get_by_id(db, device_id)

# PROTEGIDO: Solo Admin o Support pueden actualizar equipos
@router.put("/{device_id}", response_model=DeviceResponse, summary="Actualizar dispositivo por completo")
def update_device(device_id: int, device_data: DeviceCreate, db: Session = Depends(get_db), allowed_user: UserModel = Depends(require_admin_or_support)):
    return DeviceService.update(db, device_id, device_data)

# PROTEGIDO: Exclusivo para Administradores
@router.delete("/{device_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar un dispositivo")
def delete_device(device_id: int, db: Session = Depends(get_db), allowed_user: UserModel = Depends(require_admin_only)):
    DeviceService.delete(db, device_id)
    return None