import requests
from app.config import settings

OPENROUTER_API_KEY = settings.OPENROUTER_API_KEY
OPENROUTER_MODEL = "qwen/qwen3-30b-a3b:free"  # твоя модель

def ask_openrouter(prompt: str, chord: str) -> str:
    full_prompt = (
        f"Zde je akord: {chord}. "
        f"Navrhni, prosím, harmonickou progresi v tomto stylu: {prompt}. "
        f"Uveď 3–4 akordy oddělené šipkami →."
    )

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:3000",  # или твой домен
        "X-Title": "Chordify AI Client",
    }

    body = {
        "model": OPENROUTER_MODEL,
        "messages": [{"role": "user", "content": full_prompt}],
        "temperature": 0.7,
    }

    try:
        response = requests.post("https://openrouter.ai/api/v1/chat/completions", json=body, headers=headers)
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"[❌] OpenRouter API error: {e}")
        return "❗ Chyba: AI odpověď selhala."
