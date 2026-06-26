# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from app.limiter import limiter
# Importación de Enrutadores existentes y nuevos
from app.auth.auth_routes import router as auth_router
from app.routes.user_routes import router as user_router
from app.routes.device_routes import router as device_router
from app.routes.loan_routes import router as loan_router

# Importación del Middleware personalizado (Fase 10)
from app.middlewares.request_middleware import RequestMiddleware

# 1. Configuración de Rate Limiting (Fase 11)
limiter = Limiter(key_func=get_remote_address)

# 2. Inicialización de FastAPI con Metadatos avanzados de Swagger (Fase 12)
app = FastAPI(
    title="device_systems API",
    description="API REST segura para la gestión, control e inventario de usuarios, dispositivos y préstamos tecnológicos.",
    version="3.0.0",
    swagger_ui_parameters={"docExpansion": "list"}
)

# Vincular el limitador de peticiones y su manejador de errores a la app
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# 3. Configuración del Middleware de CORS (Fase 9)
# Permite conectar frontends locales como React (3000) o Vite (5173) de forma segura
origins = [
    "http://localhost:5173",
    "http://localhost:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 4. Registrar nuestro Middleware Personalizado (Fase 10)
app.add_middleware(RequestMiddleware)

# 5. Inclusión de Rutas en el orden lógico requerido
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(device_router)
app.include_router(loan_router)

@app.get("/", tags=["Security"])
def root():
    return {"message": "device_systems API funcionando con seguridad activa"}