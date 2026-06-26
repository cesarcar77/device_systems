# app/middlewares/request_middleware.py
import time
import uuid
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

class RequestMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # 1. Generar o interceptar un ID único para la petición
        request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        
        # 2. Registrar el tiempo exacto en que inicia la petición
        start_time = time.time()
        
        # 3. Permitir que la petición continúe su flujo hacia el endpoint
        response: Response = await call_next(request)
        
        # 4. Calcular el tiempo transcurrido
        process_time = time.time() - start_time
        
        # 5. Inyectar las cabeceras requeridas por la guía del SENA
        response.headers["X-App-Name"] = "device_systems"
        response.headers["X-Process-Time"] = f"{process_time:.4f}"
        response.headers["X-Request-ID"] = request_id
        
        # 6. Imprimir en la consola para logs y trazabilidad en desarrollo
        print(f"[LOG] Método: {request.method} | Ruta: {request.url.path} | Estado: {response.status_code} | Tiempo: {process_time:.4f}s | ID: {request_id}")
        
        return response