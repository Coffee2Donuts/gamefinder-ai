from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# Crear la aplicación FastAPI
app = FastAPI(title="GameFinder AI", description="API para recomendaciones de juegos usando IA")

# Configurar CORS para permitir solicitudes desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar los orígenes permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Endpoint raíz
@app.get("/")
async def root():
    return {"message": "Bienvenido a GameFinder AI API", "version": "1.0", "docs": "/docs"}

# Modelo para registro de usuario
class UsuarioRegistro(BaseModel):
    username: str
    password: str

# Modelo para login
class UsuarioLogin(BaseModel):
    username: str
    password: str

# Modelo para solicitud de recomendación
class RecomendacionRequest(BaseModel):
    game: str

# Endpoint para registrar usuario
@app.post("/register")
async def register(user: UsuarioRegistro):
    # En una versión real, aquí se guardaría el usuario en una base de datos
    # Por ahora, solo devolvemos un mensaje de éxito
    return {"message": "Usuario registrado exitosamente"}

# Endpoint para login
@app.post("/login")
async def login(user: UsuarioLogin):
    # Verificación falsa de credenciales
    # En una versión real, se verificaría contra la base de datos
    if user.username and user.password:
        # Devolver un token JWT falso
        return {"token": "fake-jwt-token-12345"}
    return {"error": "Credenciales inválidas"}

# Endpoint para recomendaciones de IA
@app.post("/ai-recommend")
async def recommend(request: RecomendacionRequest):
    # Recomendaciones falsas basadas en el juego proporcionado
    # En una versión real, aquí se usaría un modelo de IA para generar recomendaciones
    recomendaciones = [
        f"Juego similar a {request.game}: Acción Extrema",
        f"Juego similar a {request.game}: Aventura Épica",
        f"Juego similar a {request.game}: Estrategia Inteligente"
    ]
    return {"recommendations": recomendaciones}