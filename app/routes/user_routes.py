from fastapi import APIRouter, Depends, Query, status
from typing import List, Optional
from app.schemas.user_schema import UserCreate, UserUpdatePartial, UserResponse
from app.services.user_service import UserService
from app.dependencies.user_dependencies import get_user_or_404, verify_api_headers

# Configuración de metadatos solicitada en la Fase 8
router = APIRouter(
    prefix="/users", 
    tags=["Users"],
    dependencies=[Depends(verify_api_headers)] # Aplica las cabeceras a todas las rutas
)

@router.get("/", response_model=List[UserResponse], summary="Listar usuarios", description="Retorna todos los usuarios con filtros opcionales de rol y estado activo.")
def get_users(role: Optional[str] = Query(None, description="Filtrar por rol"), is_active: Optional[bool] = Query(None, description="Filtrar por estado activo")):
    return UserService.get_all(role, is_active)

@router.get("/{user_id}", response_model=UserResponse, summary="Consultar usuario por ID")
def get_user_by_id(usuario: dict = Depends(get_user_or_404)):
    return usuario

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED, summary="Registrar nuevo usuario")
def create_user(user: UserCreate):
    return UserService.create(user)

@router.put("/{user_id}", response_model=UserResponse, summary="Actualización completa de usuario")
def update_user_complete(user_data: UserCreate, usuario_existente: dict = Depends(get_user_or_404)):
    return UserService.update_complete(usuario_existente, user_data)

@router.patch("/{user_id}", response_model=UserResponse, summary="Actualización parcial de usuario")
def update_user_partial(user_data: UserUpdatePartial, usuario_existente: dict = Depends(get_user_or_404)):
    return UserService.update_partial(usuario_existente, user_data)

@router.delete("/{user_id}", summary="Eliminar usuario", description="Elimina de forma permanente un usuario del sistema.")
def delete_user(usuario_existente: dict = Depends(get_user_or_404)):
    return UserService.delete(usuario_existente)