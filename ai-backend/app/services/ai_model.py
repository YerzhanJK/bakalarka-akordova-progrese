import librosa
import numpy as np
from numpy import dot
from numpy.linalg import norm
from app.services.chord_templates import CHORD_TEMPLATES

def detect_chord_from_audio(audio_path: str) -> str:
    y, sr = librosa.load(audio_path, sr=None)

    energy = np.mean(np.abs(y))
    if energy < 0.01:
        return "Žádný zvuk"

    # Výpočet RMS energie
    rms = librosa.feature.rms(y=y)[0]
    threshold = np.median(rms)

    # Výpočet chromatogramu
    chroma = librosa.feature.chroma_stft(y=y, sr=sr)

    # Použijeme pouze framy s RMS nad mediánem
    strong_frames = rms > threshold
    if not np.any(strong_frames):
        return "Příliš slabý signál"

    chroma_filtered = chroma[:, strong_frames]
    chroma_vector = np.mean(chroma_filtered, axis=1)
    chroma_vector = chroma_vector / norm(chroma_vector)

    similarities = []
    for chord, template in CHORD_TEMPLATES.items():
        template_norm = template / norm(template)
        similarity = dot(chroma_vector, template_norm) / (norm(chroma_vector) * norm(template_norm))
        similarities.append((chord, similarity))

    similarities.sort(key=lambda x: x[1], reverse=True)

    # Top-3 výsledky pro ladění
    print("\n🎯 Top-3 shody:")
    for chord, score in similarities[:3]:
        print(f" - {chord}: {score:.4f}")

    best_chord, best_score = similarities[0]
    second_chord, second_score = similarities[1]

    # Pokud je rozdíl mezi 1. a 2. shodou malý, označíme výsledek jako nejistý
    if best_score - second_score < 0.03:
        print(f"[⚠️] Nejisté: {best_chord} ≈ {second_chord}")
        return f"{best_chord} (?)"

    return best_chord
