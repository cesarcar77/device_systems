import sys
import os
from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context

# 1. Asegurar la ruta del proyecto
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# 2. Importar únicamente la Base y los modelos de forma modular
from app.database.connection import Base
import app.models.user_model
import app.models.device_model
import app.models.loan_model

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 3. Vincular la metadata directamente
target_metadata = Base.metadata

def run_migrations_offline() -> None:
    url = "mysql+pymysql://root:@localhost:3306/device_systems"
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    configuration = config.get_section(config.config_ini_section, {})
    configuration["sqlalchemy.url"] = "mysql+pymysql://root:@localhost:3306/device_systems"

    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, 
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()