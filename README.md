## Evidencias de Pruebas y Funcionamiento (Swagger UI)

A continuación se presentan las capturas de pantalla tomadas desde la documentación interactiva de Swagger UI (`http://127.0.0.1:8000/docs`) que certifican el correcto funcionamiento de la API REST.

### 1. Interfaz Principal de Swagger UI
Muestra la estructura global de los endpoints del recurso `users` y la metadata de la aplicación.

![Documentación de Swagger UI](imagenes/api_home.png)

---

### 2. Evidencia de Pruebas: GET /users
Prueba exitosa que retorna la lista de usuarios precargados en la base de datos simulada en memoria, incluyendo las cabeceras HTTP personalizadas `X-App-Name` y `X-API-Version`.

![Prueba Endpoint GET](imagenes/pruebas_get.png)

---

### 3. Evidencia de Pruebas: POST /users
Prueba de creación de un nuevo usuario enviando el cuerpo JSON correspondiente y recibiendo la respuesta con el código de estado `201 Created`.

![Prueba Endpoint POST](imagenes/pruebas_post.png)

---

### 4. Evidencia de Validaciones y Manejo de Errores
Captura que demuestra el funcionamiento de las restricciones de **Pydantic v2**:
* Intento de registro con un correo electrónico duplicado (Retorna error `400 Bad Request`).
* Validación del campo `role` con valores no permitidos o nombres de longitud menor a 3 caracteres (Retorna error `422 Unprocessable Entity`).

![Pruebas de Validación de Errores](imagenes/validacion_error.png)


# Device Systems - API REST Avanzada de Gestión de Usuarios (v2.0.0)

## Descripción
Este proyecto es la evolución técnica de la API REST para el ecosistema `device_systems`. Se transformó la solución inicial incorporando un CRUD completo (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`), aplicando principios de arquitectura limpia para separar responsabilidades y utilizando el patrón de **Inyección de Dependencias** propio de FastAPI para optimizar la reutilización de código y el manejo estructurado de excepciones.

## 🏗️ Estructura del Proyecto (Arquitectura por Capas)
Para garantizar la escalabilidad y el mantenimiento del software, el código se ha modularizado de la siguiente manera:

* **`app/data/`**: Contiene la persistencia temporal en memoria (`users_db.py`).
* **`app/schemas/`**: Esquemas de validación de datos con **Pydantic v2** para flujos de entrada, salida y actualizaciones parciales.
* **`app/services/`**: Lógica de negocio pura de la aplicación (CRUD, control de duplicados y reglas de negocio).
* **`app/dependencies/`**: Funciones transversales reutilizables mediante `Depends()`.
* **`app/routes/`**: Controladores de enrutamiento que exponen los endpoints de la API.

---

## 🛠️ Tecnologías y Entorno
* **Python 3.14**
* **FastAPI / Uvicorn**
* **Pydantic v2** (Validación de tipos y formatos de correo de extremo a extremo)

### Ejecución en Entorno Local (Nueva Computadora)
Si descargas o clonas este proyecto en un equipo nuevo, recuerda inicializar el entorno:

# 1. Crear entorno virtual
python -m venv .venv

# 2. Activar entorno virtual
source .venv/Scripts/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Levantar servidor
python -m uvicorn app.main:app --reload

Método,Endpoint,Código Exitoso,Descripción
GET,/users,200 OK,"Lista usuarios con filtros opcionales (role, is_active)."
GET,/users/{user_id},200 OK,Consulta detallada de un usuario por su ID.
POST,/users,201 Created,Registra un nuevo usuario con validación estricta.
PUT,/users/{user_id},200 OK,Modificación o reemplazo completo de la entidad de usuario.
PATCH,/users/{user_id},200 OK,Actualización parcial (permite modificar campos individuales).
DELETE,/users/{user_id},200 OK o 204,Remueve un usuario de forma definitiva de la base de datos.

💉 Mecanismo de Inyección de Dependencias (Depends())
Se implementó el patrón Dependency Injection a través de la función integrada Depends() de FastAPI en dos niveles fundamentales:

Cabeceras Globales (verify_api_headers): Vinculada directamente al enrutador de usuarios. Fuerza a que cada respuesta HTTP de la API, sin importar el método, inyecte de forma automática las cabeceras requeridas por la organización:

X-App-Name: device_systems

X-API-Version: 2.0.0

Validación de Entidades (get_user_or_404): Unifica la lógica de búsqueda por ID a través de un parámetro de ruta. Si el ID no existe en memoria, la dependencia interrumpe el ciclo de vida de la petición de inmediato, previniendo código repetitivo en los métodos del CRUD.

🛡️ Manejo Profesional de Errores e Infracciones
Las excepciones de la API se gestionan mediante HTTPException, retornando payloads estructurados para facilitar el consumo en el frontend:

Usuario Inexistente (404 Not Found): Gatillado por la dependencia cuando el ID consultado en PUT, PATCH, DELETE o GET no existe.

Datos de Actualización Vacíos (400 Bad Request): Controlado en el método PATCH si el JSON enviado por el cliente no contiene ninguna propiedad clave modificable.

Conflicto de Identidad o Correo Duplicado (400 Bad Request): Validado en la creación o modificación si el correo electrónico colisiona con registros de otros usuarios del sistema.

📸 Evidencias de Pruebas (Swagger UI & ReDoc)
1. Panel de Documentación Completa (Swagger UI)
2. Panel de Documentación Alternativa (ReDoc)
3. Evidencias del CRUD Avanzado y Errores Controlados

![Panel de Documentación](imagenes/api_home_v2.png)
![Panel de Documentación](imagenes/redoc_v2.png)

# Device Systems API - Avanzado (FastAPI + SQLAlchemy + Alembic)

Evolución del sistema de gestión de inventario y préstamo de equipos tecnológicos incorporando asociaciones relacionales, migraciones controladas y consultas avanzadas con Joins.

## 🚀 Fases del Proyecto Implementadas

### 1. Inicialización y Migraciones con Alembic
* Inicialización del entorno de migraciones.
* Configuración de la metadata modular en `env.py`.
* Generación automática de la migración para las tablas `devices` y `loans`.

> **Evidencia alembic init:**
> ![alembic_init](imagenes/Captura%20de%20ejecución%20de%20alembic%20init.png)

> **Evidencia creación de migración:**
> ![alembic_revision](imagenes/--autogenerate.png)

> **Evidencia aplicación de migración:**
> ![alembic_upgrade](imagenes/Crear%20dispositivo.png)

### 2. Estructura de Tablas en la Base de Datos
Sincronización exitosa con el motor de base de datos MySQL a través de XAMPP.

> **Evidencia phpMyAdmin:**
> ![Aquí pones la captura que me mandaste donde se ven las tablas `devices`, `loans`, `users` y `alembic_version`](imagenes/Tablas%20en%20phpadmin.png)

### 3. Documentación e Interfaz de Swagger
Estructuración de endpoints organizados por los tags exigidos: Users, Devices y Loans.

> **Evidencia Swagger UI:**
> ![Modulos desplegados](imagenes/modulos%20desplegados.png)

---

## 🧠 Reflexión sobre la importancia de las Migraciones y el Modelado Relacional

1. **Migraciones con Alembic:** Centralizar el control de versiones de la base de datos directamente en el código del backend elimina el riesgo de desincronización entre desarrolladores. Permite rastrear cambios estructurales con la misma precisión con la que Git rastrea el código fuente.
2. **Modelado Relacional y Joins:** El uso de relaciones bidireccionales (`relationship`) y restricciones de integridad referencial (`ForeignKey`) asegura que no existan datos huérfanos (como un préstamo sin usuario). Las consultas optimizadas con Joins permiten construir payloads JSON jerárquicos y limpios esenciales para el consumo de aplicaciones modernas.

# Sistema de Gestión e Inventario de Equipos Tecnológicos - API Seguridad

## 🛠️ Descripción del Proyecto
Esta sección detalla la implementación de la capa de autenticación, autorización y seguridad para la API REST del sistema de inventario de equipos. Se incorporó hashing de contraseñas con Bcrypt, tokens JWT, Rate Limiting (SlowAPI) y middlewares de auditoría.

---

## 🚀 Evidencias de Pruebas Funcionales (Fase 13)

### 1. Registro de Usuario Exitoso (Admin)
Se verifica la creación del usuario administrador en la base de datos con la contraseña encriptada.
![Registro Exitoso](imageneS/captura%201%20resgistro.png)

### 2. Validación de Contraseñas Fuertes
Pydantic frena las peticiones si la contraseña no cumple con los criterios de seguridad (Mayúsculas, caracteres especiales y longitud).
![Validación Pydantic](imagenes/captrura2%20registro%20con%20contraseña%20debil.png)

### 3. Autenticación y Generación de Token JWT
El endpoint `/auth/login` valida las credenciales contra MySQL y genera el token Bearer de acceso.
![Login JWT](imagenes/captura4%20inico%20de%20sesion%20por%20token.png)

### 4. Consumo de Endpoint Protegido (`/auth/me`)
Uso del token generado en la cabecera de autorización para recuperar los datos del perfil activo.
![Endpoint Protegido](imagenes/captura5%20consulta%20datos.png)

### 5. Control de Peticiones (Rate Limiting - 429)
Demostración del bloqueo automático del servidor tras exceder el límite de peticiones configurado por minuto.
![Rate Limiting](./ruta_a_tus_imagenes/captura6_limit.png)

### 6. Control de Acceso (403 Forbidden) y Auditoría de Cabeceras
Validación del sistema bloqueando usuarios no autentificados y muestra de las cabeceras `x-request-id` y `x-process-time` inyectadas por el middleware.
![Middleware y Seguridad](./ruta_a_tus_imagenes/captura7_headers.png)