# ai_model.py
import re
import requests
from app.services.audio_to_chord import detect_chord_from_audio

IO_AI_URL   = "https://api.intelligence.io.solutions/api/v1/chat/completions"
IO_AI_MODEL = "deepseek-ai/DeepSeek-R1-0528"
IO_AI_TOKEN = "io-v2-eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJvd25lciI6IjBiY2E4MTcwLWQwOWQtNDAwZi04NzZlLTg5MWJkYTE3MWFlNCIsImV4cCI6NDkwODY2OTIzN30.YQVCODWEw-EzoPZemRBtBy_2nuVMdt2rIHCz3_fLqNhipOuwKNynFY6DJp8iMqiwLX6nw2tHl5tT1uk-evF_qQ"

def _strip_think(text: str) -> str:
    return re.sub(r"<think>.*?</think>\s*", "", text, flags=re.DOTALL).strip()

def _call_io_ai(style_prompt: str, chord: str) -> str:
    """Никакой магии: только запрос к IO AI с уже готовым аккордом."""
    user_prompt = (
        f"Исходный распознанный аккорд: {chord}.\n"
        f"Дай ровно 3–4 аккорда в одном стиле.\n"
        f"Стиль/настроение: {style_prompt}\n"
        f"Формат: Cmaj7 → F7 → G7 → Cmaj7\n"
        f"Только прогрессия, без объяснений."
    )
    payload = {
        "model": IO_AI_MODEL,
        "messages": [
            {"role": "system", "content": "Ты музыкальный помощник-композитор. Отвечай только прогрессией аккордов."},
            {"role": "user", "content": user_prompt},
        ],
    }
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {IO_AI_TOKEN}"}
    r = requests.post(IO_AI_URL, json=payload, headers=headers, timeout=60)
    r.raise_for_status()
    data = r.json()
    return _strip_think(data["choices"][0]["message"]["content"])

def compose_progression_from_audio(audio_path: str, style_prompt: str) -> dict:
    """
    Склейка: (1) распознать аккорд твоей функцией -> (2) отправить в IO AI.
    Твою detect_chord_from_audio не меняем.
    """
    detected = detect_chord_from_audio(audio_path)

    # уважаем особые статусы твоей функции:
    if detected in {"Žádný zvuk", "Příliš slabý signál"}:
        return {"detected_chord": detected, "progression": ""}

    # если «Cmaj7 (?)» — убираем вопрос при передаче в модель, но наружу вернём как есть
    chord_for_model = detected.replace(" (?)", "").strip()

    progression = _call_io_ai(style_prompt, chord_for_model)
    return {"detected_chord": detected, "progression": progression}
