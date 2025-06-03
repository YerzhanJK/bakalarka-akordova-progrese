from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
import tempfile
import os

from app.services.ai_model import detect_chord_from_audio
from app.services.chord_progressions import get_chord_progression

router = APIRouter()

@router.get("/hello")
async def hello():
    return {"message": "Hello from FastAPI!"}

class ChordRequest(BaseModel):
    chord: str

@router.post("/analyze-chord")
async def analyze_chord(request: ChordRequest):
    recommended = get_chord_progression(request.chord)
    return {
        "input_chord": request.chord,
        "recommended_progression": recommended
    }

@router.post("/analyze-audio")
async def analyze_audio(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_audio:
        temp_audio.write(await file.read())
        temp_audio.flush()
        audio_path = temp_audio.name

    try:
        detected_chord = detect_chord_from_audio(audio_path)

        if detected_chord == "Нет звука":
            return {
                "detected_chord": detected_chord,
                "recommended_progression": []
            }

        recommended = get_chord_progression(detected_chord)
    finally:
        os.remove(audio_path)

    return {
        "detected_chord": detected_chord,
        "recommended_progression": recommended
    }
