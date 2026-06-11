# app/services/user_service.py
from sqlalchemy.orm import Session
from app.models.user_model import UserModel
from app.schemas.user_schema import UserCreate, UserUpdate, UserPatch
from typing import Optional

# 1. BUSCAR USUARIO POR ID
def get_user_by_id(db: Session, user_id: int):
    return db.query(UserModel).filter(UserModel.id == user_id).first()

# 2. BUSCAR USUARIO POR EMAIL (Útil para evitar duplicados)
def get_user_by_email(db: Session, email: str):
    return db.query(UserModel).filter(UserModel.email == email).first()

# 3. LISTAR USUARIOS CON FILTROS Y ORDENAMIENTO
def get_users(
    db: Session, 
    role: Optional[str] = None, 
    is_active: Optional[bool] = None, 
    order_by: Optional[str] = "name"
):
    query = db.query(UserModel)
    
    # Filtrar por rol si se solicita
    if role:
        query = query.filter(UserModel.role == role)
        
    # Filtrar por estado (activo/inactivo) si se solicita
    if is_active is not None:
        query = query.filter(UserModel.is_active == is_active)
        
    # Ordenamiento por nombre o fecha de creación
    if order_by == "created_at":
        query = query.order_by(UserModel.created_at.desc())
    else:
        query = query.order_by(UserModel.name.asc())
        
    return query.all()

# 4. CREAR USUARIO
def create_user(db: Session, user: UserCreate):
    db_user = UserModel(
        name=user.name,
        email=user.email,
        role=user.role
    )
    db.add(db_user)       # Agrega el objeto a la sesión
    db.commit()          # Guarda los cambios en la base de datos
    db.refresh(db_user)    # Trae el ID generado automáticamente
    return db_user

# 5. ACTUALIZACIÓN COMPLETA (PUT)
def update_user_complete(db: Session, db_user: UserModel, user_data: UserUpdate):
    db_user.name = user_data.name
    db_user.email = user_data.email
    db_user.role = user_data.role
    db_user.is_active = user_data.is_active
    
    db.commit()
    db.refresh(db_user)
    return db_user

# 6. ACTUALIZACIÓN PARCIAL (PATCH)
def update_user_partial(db: Session, db_user: UserModel, user_data: UserPatch):
    # Convertimos el esquema a diccionario excluyendo lo que venga como None
    update_dict = user_data.model_dump(exclude_unset=True)
    
    for key, value in update_dict.items():
        setattr(db_user, key, value)   # Cambia dinámicamente las propiedades del modelo
        
    db.commit()
    db.refresh(db_user)
    return db_user

# 7. ELIMINAR USUARIO
def delete_user(db: Session, db_user: UserModel):
    db.delete(db_user)
    db.commit()
    return True