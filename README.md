# GameFinder AI - API Backend

Este es un proyecto de API backend minimalista construido con FastAPI para el sistema GameFinder AI. Versión 1 para proyecto universitario.

## Requisitos

- Python 3.7+
- FastAPI
- Uvicorn

## Instalación

1. Clona o descarga este proyecto.
2. Navega al directorio del proyecto:
   ```
   cd "d:\Visual Projects\GameFinder AI"
   ```
3. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```

## Ejecutar la API

Para ejecutar la API usando Uvicorn, usa el siguiente comando:

```
uvicorn main:app --reload
```

Esto iniciará el servidor en `http://127.0.0.1:8000`.

## Endpoints

### POST /register
Registra un nuevo usuario.

**Cuerpo de la solicitud:**
```json
{
  "username": "ejemplo_usuario",
  "password": "contraseña_segura"
}
```

**Respuesta exitosa:**
```json
{
  "message": "Usuario registrado exitosamente"
}
```

### POST /login
Inicia sesión y devuelve un token JWT falso.

**Cuerpo de la solicitud:**
```json
{
  "username": "ejemplo_usuario",
  "password": "contraseña_segura"
}
```

**Respuesta exitosa:**
```json
{
  "token": "fake-jwt-token-12345"
}
```

### POST /ai-recommend
Obtiene recomendaciones de juegos basadas en IA.

**Cuerpo de la solicitud:**
```json
{
  "game": "Minecraft"
}
```

**Respuesta exitosa:**
```json
{
  "recommendations": [
    "Juego similar a Minecraft: Acción Extrema",
    "Juego similar a Minecraft: Aventura Épica",
    "Juego similar a Minecraft: Estrategia Inteligente"
  ]
}
```

## Documentación Interactiva

Una vez que el servidor esté ejecutándose, puedes acceder a la documentación interactiva de FastAPI en:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Frontend (interfaz)

Se incluye una interfaz mínima en `frontend/index.html` que consume el endpoint `POST /ai-recommend`.

1. Ejecuta el backend:
   ```
   uvicorn main:app --reload
   ```
2. Abre el frontend en el navegador:
   - Opción simple: doble clic en `frontend/index.html`.
   - Opción servidor (recomendado):
     ```
     python -m http.server 3000 --directory frontend
     ```
     y luego visita `http://127.0.0.1:3000`.

> Asegúrate de que el backend esté corriendo en `http://127.0.0.1:8000` antes de usar la interfaz.

## Notas

Esta es una versión V1 minimalista para fines educativos. En versiones futuras, se implementarán:
- Almacenamiento real de usuarios
- Autenticación JWT real
- Integración con modelos de IA reales
- Base de datos