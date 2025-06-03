import socketio
from app.services.chord_progressions import get_chord_progression

sio = socketio.AsyncServer(
    async_mode='asgi',
    cors_allowed_origins=['http://127.0.0.1:3000', 'http://localhost:3000']
)

@sio.event
async def connect(sid, environ):
    print("Klient se připojil:", sid)

@sio.event
async def disconnect(sid):
    print("Klient se odpojil:", sid)

@sio.event
async def play_chord(sid, data):
    """
    Zpracování uživatelské události 'play_chord'.
    Očekáváme, že data obsahují klíč 'chord'.
    """
    chord = data.get("chord", "C")  # Výchozí hodnota je "C"
    recommended = get_chord_progression(chord)

    # Odeslání odpovědi konkrétnímu klientovi, který poslal požadavek
    await sio.emit(
        "chord_response",
        {
            "input_chord": chord,
            "recommended_progression": recommended
        },
        to=sid
    )
