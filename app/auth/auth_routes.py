# app/auth/auth_routes.py
from app.limiter import limiter
from fastapi import Request # Necesario para el rate limit
from app.dependencies.auth_dependency import get_current_active_user
from app.models.user_model import UserModel
from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.schemas.auth_schema import UserRegister, Token
from app.auth.auth_service import AuthService
from app.dependencies.database_dependency import get_db

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@router.post("/register", status_code=status.HTTP_201_CREATED, summary="Registrar un nuevo usuario seguro")
def register(user_data: UserRegister, db: Session = Depends(get_db)):
    user = AuthService.register_user(db, user_data)
    return {"message": "Usuario registrado con éxito", "user_id": user.id, "email": user.email}

@router.post("/login", response_model=Token, summary="Iniciar sesión para obtener el token JWT")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # form_data.username se mapeará automáticamente al campo email
    return AuthService.authenticate_user(db, form_data.username, form_data.password)

@router.get("/me", summary="Obtener los datos del usuario autenticado actual")
def get_me(current_user: UserModel = Depends(get_current_active_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role,
        "is_active": current_user.is_active,
        "created_at": current_user.created_at
    }
@router.post("/register", status_code=status.HTTP_201_CREATED, summary="Registrar un nuevo usuario seguro")
@limiter.limit("3/minute") # <-- LÍMITE SUGERIDO POR LA GUÍA
def register(user_data: UserRegister, request: Request, db: Session = Depends(get_db)):
    user = AuthService.register_user(db, user_data)
    return {"message": "Usuario registrado con éxito", "user_id": user.id, "email": user.email}

# 3. Modifica el endpoint de login agregando (request: Request) y el decorador:
@router.post("/login", response_model=Token, summary="Iniciar sesión para obtener el token JWT")
@limiter.limit("5/minute") # <-- LÍMITE SUGERIDO POR LA GUÍA
def login(request: Request, form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return AuthService.authenticate_user(db, form_data.username, form_data.password)