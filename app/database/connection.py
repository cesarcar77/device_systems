# app/database/connection.py
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# 1. Ruta de la base de datos SQLite
DATABASE_URL = "mysql+pymysql://root:@localhost:3306/device_systems"

#"sqlite:///./device_systems.db"

# 2. Crear el motor (engine). El argumento 'check_same_thread' es exclusivo de SQLite
engine = create_engine(DATABASE_URL)

# 3. Crear la fábrica de sesiones
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Clase base para heredar los modelos de la base de datos
Base = declarative_base()