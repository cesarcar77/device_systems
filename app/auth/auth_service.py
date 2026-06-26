# app/auth/auth_service.py
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user_model import UserModel
from app.schemas.auth_schema import UserRegister
from app.auth.security import get_password_hash, verify_password, create_access_token

class AuthService:

    @staticmethod
    def register_user(db: Session, user_data: UserRegister):
        # 1. Validar si el email ya existe
        existing_user = db.query(UserModel).filter(UserModel.email == user_data.email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El correo electrónico ya se encuentra registrado"
            )
        
        # 2. Encriptar la contraseña (Fase 5 y 7)
        hashed_pwd = get_password_hash(user_data.password)
        
        # 3. Crear la instancia del modelo
        new_user = UserModel(
            name=user_data.name,
            email=user_data.email,
            hashed_password=hashed_pwd,
            role=user_data.role,
            is_active=True
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user

    @staticmethod
    def authenticate_user(db: Session, email: str, password: str):
        # 1. Buscar al usuario por email
        user = db.query(UserModel).filter(UserModel.email == email).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciales incorrectas"
            )
        
        # 2. Verificar la contraseña cifrada
        if not verify_password(password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciales incorrectas"
            )
            
        # 3. Validar si el usuario está activo
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="El usuario se encuentra inactivo"
            )
            
        # 4. Generar el Token de acceso incluyendo el rol
        access_token = create_access_token(data={"sub": user.email, "role": user.role})
        return {"access_token": access_token, "token_type": "bearer"}