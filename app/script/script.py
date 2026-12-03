import base64
import mimetypes
import os
import sys

import httpx
from dotenv import load_dotenv

if __name__ == "__main__":
    load_dotenv()
    
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"  # "gemini-3.8-flash"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"


def analyze(image_path: str) -> str:
    # 1. Прочитаме снимката и я кодираме в Base64
    with open(image_path, "rb") as f:
        image_b64 = base64.b64encode(f.read()).decode("ascii")

    # 2. Определяме типа (image/jpeg, image/png ...)
    mime_type = mimetypes.guess_type(image_path)[0] or "image/jpeg"

    # 3. Тяло на заявката: текст + снимка
    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [
                    {
                        "text": "Какво виждаш на снимката "
                        "Отговори на български с едно или две изречения и. изведи списък със детайлите."
                    },
                    {"inlineData": {"mimeType": mime_type, "data": image_b64}},
                ],
            }
        ]
    }

    # 4. Изпращаме заявката с ключа в заглавие
    headers = {"Content-Type": "application/json", "x-goog-api-key": API_KEY}
    response = httpx.post(URL, headers=headers, json=payload, timeout=45)
    response.raise_for_status()  # хвърля грешка при 4xx/5xx

    # 5. Вадим текста от отговора
    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "app/script/Batko-1.jpg"
    print(analyze(path))


# if __name__ == "__main__": значи:
# „изпълни този код само ако файлът е пуснат директно, а не импортиран от друг файл“.
