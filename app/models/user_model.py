# app/models/user_model.py
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from app.database.connection import Base

class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    # unique=True evita que se registren correos duplicados en la base de datos
    email = Column(String, unique=True, nullable=False, index=True)
    role = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)