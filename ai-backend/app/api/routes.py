from fastapi import APIRouter, UploadFile, File, Form
from app.services.audio_to_chord import detect_chord_from_audio
from app.services.openrouter_service import ask_openrouter
import tempfile

router = APIRouter()

@router.post("/analyze-audio")
async def analyze_audio(audio: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(await audio.read())
        tmp_path = tmp.name

    chord = detect_chord_from_audio(tmp_path)

    return {
        "detected_chord": chord
    }

@router.post("/ask-openrouter")
async def ask_openrouter_endpoint(
    prompt: str = Form(...),
    chord: str = Form(...)
):
    response = ask_openrouter(prompt, chord)
    return {"response": response}
