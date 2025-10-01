# io_net.py
import requests
import re

IO_AI_URL   = "https://api.intelligence.io.solutions/api/v1/chat/completions"
IO_AI_MODEL = "deepseek-ai/DeepSeek-R1-0528"
IO_AI_TOKEN = "io-v2-eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJvd25lciI6IjBiY2E4MTcwLWQwOWQtNDAwZi04NzZlLTg5MWJkYTE3MWFlNCIsImV4cCI6NDkwODY2OTIzN30.YQVCODWEw-EzoPZemRBtBy_2nuVMdt2rIHCz3_fLqNhipOuwKNynFY6DJp8iMqiwLX6nw2tHl5tT1uk-evF_qQ"  # твой ключ

def strip_think(text: str) -> str:
    """Убираем служебные <think>...</think>"""
    return re.sub(r"<think>.*?</think>\s*", "", text, flags=re.DOTALL).strip()

def ask_io_ai(prompt: str, chord: str) -> str:
    """Отправка запроса в IO AI с уже готовым аккордом."""
    user_prompt = (
        f"Исходный распознанный аккорд: {chord}.\n"
        f"Дай ровно 3–4 аккорда в одном стиле.\n"
        f"Стиль/настроение: {prompt}\n"
        f"Формат: Cmaj7 → F7 → G7 → Cmaj7\n"
        f"Только прогрессия, без пояснений."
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
    return strip_think(data["choices"][0]["message"]["content"])
