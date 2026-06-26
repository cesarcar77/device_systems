# app/routes/user_routes.py
from app.limiter import limiter
from fastapi import Request
from app.dependencies.auth_dependency import get_current_active_user
from app.models.user_model import UserModel
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
# Importamos lo que construimos en los pasos anteriores
from app.dependencies.database_dependency import get_db
from app.schemas.user_schema import UserCreate, UserUpdate, UserPatch, UserResponse
from app.services import user_service

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

# 1. CREAR USUARIO (POST)
@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED, summary="Crear un nuevo usuario")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    # Validamos si el email ya existe en la BD
    db_user = user_service.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="El email ya se encuentra registrado."
        )
    return user_service.create_user(db=db, user=user)

# 2. OBTENER TODOS LOS USUARIOS CON FILTROS (GET)
@router.get("/", response_model=List[UserResponse], summary="Obtener lista de usuarios con filtros")
def read_users(
    role: Optional[str] = Query(None, description="Filtrar por rol (admin, support, user)"),
    is_active: Optional[bool] = Query(None, description="Filtrar por estado activo (true/false)"),
    order_by: Optional[str] = Query("name", description="Ordenar por 'name' o 'created_at'"),
    db: Session = Depends(get_db)
):
    return user_service.get_users(db, role=role, is_active=is_active, order_by=order_by)

# 3. OBTENER UN USUARIO POR ID (GET)
@router.get("/{user_id}", response_model=UserResponse, summary="Obtener un usuario por su ID")
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = user_service.get_user_by_id(db, user_id=user_id)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Usuario no encontrado."
        )
    return db_user

# 4. ACTUALIZAR USUARIO COMPLETO (PUT)
@router.put("/{user_id}", response_model=UserResponse, summary="Actualizar completamente un usuario")
def update_user(user_id: int, user_data: UserUpdate, db: Session = Depends(get_db)):
    db_user = user_service.get_user_by_id(db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado para actualizar.")
    
    # Verificar si intenta cambiar a un email que ya pertenece a otro usuario
    if user_data.email != db_user.email:
        email_check = user_service.get_user_by_email(db, email=user_data.email)
        if email_check:
            raise HTTPException(status_code=400, detail="El nuevo email ya está en uso por otro usuario.")
            
    return user_service.update_user_complete(db=db, db_user=db_user, user_data=user_data)

# 5. ACTUALIZAR USUARIO PARCIAL (PATCH)
@router.patch("/{user_id}", response_model=UserResponse, summary="Actualizar parcialmente un usuario")
def patch_user(user_id: int, user_data: UserPatch, db: Session = Depends(get_db)):
    db_user = user_service.get_user_by_id(db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado.")
        
    if user_data.email and user_data.email != db_user.email:
        email_check = user_service.get_user_by_email(db, email=user_data.email)
        if email_check:
            raise HTTPException(status_code=400, detail="El email ya está en uso.")
            
    return user_service.update_user_partial(db=db, db_user=db_user, user_data=user_data)

# 6. ELIMINAR USUARIO (DELETE)
@router.delete("/{user_id}", status_code=status.HTTP_200_OK, summary="Eliminar un usuario")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = user_service.get_user_by_id(db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="No se puede eliminar un usuario inexistente.")
    user_service.delete_user(db=db, db_user=db_user)
    return {"detail": f"Usuario con ID {user_id} eliminado correctamente."}

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED, summary="Crear un nuevo usuario")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return UserService.create(db, user)

# PROTEGIDO: Solo usuarios autenticados (lleva Depends(get_current_active_user))
@router.get("/", response_model=List[UserResponse], summary="Obtener lista de usuarios con filtros")
def get_users(db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_active_user)):
    return UserService.get_all(db)

# PROTEGIDO: Solo usuarios autenticados
@router.get("/{user_id}", response_model=UserResponse, summary="Obtener un usuario por su ID")
def get_user_by_id(user_id: int, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_active_user)):
    return UserService.get_by_id(db, user_id)

@router.put("/{user_id}", response_model=UserResponse, summary="Actualizar completamente un usuario")
def update_user(user_id: int, user_data: UserCreate, db: Session = Depends(get_db)):
    return UserService.update(db, user_id, user_data)

@router.patch("/{user_id}", response_model=UserResponse, summary="Actualizar parcialmente un usuario")
def patch_user(user_id: int, user_data: dict, db: Session = Depends(get_db)):
    return UserService.patch(db, user_id, user_data)

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar un usuario")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    UserService.delete(db, user_id)
    return None

# 2. Modifica la función del GET general agregando el parámetro y el decorador:
@router.get("/", response_model=List[UserResponse], summary="Obtener lista de usuarios con filtros")
@limiter.limit("30/minute") # <-- LÍMITE SUGERIDO POR LA GUÍA
def get_users(request: Request, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_active_user)):
    return UserService.get_all(db)
