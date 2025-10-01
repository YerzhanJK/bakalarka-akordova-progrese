import uvicorn
import socketio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.sockets.websocket import sio
from app.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)

# Přidání CORS – musí být před připojením routerů
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Připojení API tras
app.include_router(router)

# Ovinutí do Socket.IO aplikace
socket_app = socketio.ASGIApp(
    socketio_server=sio,
    other_asgi_app=app,
    socketio_path="/my-socket"
)

#Spuštění serveru
if __name__ == "__main__":
    uvicorn.run(
        socket_app,
        host=settings.HOST,
        port=settings.PORT,
        log_level="info"
    )
