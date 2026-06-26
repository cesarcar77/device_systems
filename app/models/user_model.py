# app/models/user_model.py
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database.connection import Base

class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    # unique=True evita que se registren correos duplicados en la base de datos
    email = Column(String(100), unique=True, nullable=False, index=True)
    role = Column(String(50), nullable=False)
    role = Column(String(50), default="user", nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    loans = relationship("LoanModel", back_populates="user")

    hashed_password = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False, default="user") # admin, support, user
    is_active = Column(Boolean, nullable=False, default=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    