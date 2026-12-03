import base64
import os
from typing import Annotated

import httpx
from dotenv import load_dotenv
from fastapi import APIRouter, File, HTTPException, UploadFile
from pydantic import BaseModel

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"  # "gemini-3.8-flash"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
ALLOWED = ("image/jpeg", "image/png", "image/webp")

router = APIRouter(prefix="/genai", tags=["Genai"])


class AnalyzeRequest(BaseModel):
    image_base64: str  # снимката като текст
    mime_type: str = "image/jpeg"


async def ask_gemini(
    image_b64: str,
    mime_type: str,
    prompt: str = "Какво виждаш на снимката? Отговори на български.",
) -> str:
    """Праща снимката към Gemini и връща текста от отговора."""
    if not API_KEY:
        raise HTTPException(500, "Липсва GEMINI_API_KEY")

    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [
                    {"text": prompt},
                    {"inlineData": {"mimeType": mime_type, "data": image_b64}},
                ],
            }
        ]
    }
    headers = {"Content-Type": "application/json", "x-goog-api-key": API_KEY}

    async with httpx.AsyncClient(timeout=45) as client:
        resp = await client.post(URL, headers=headers, json=payload)

    if resp.status_code >= 400:
        raise HTTPException(502, f"Gemini грешка {resp.status_code}: {resp.text[:200]}")

    parts = resp.json()["candidates"][0]["content"]["parts"]
    return next(p["text"] for p in parts if "text" in p)


# # Вариант 1: снимката в тялото като JSON (BaseModel)
# @router.post("/api/analyze-json")
# async def analyze_json(body: AnalyzeRequest):
#     if body.mime_type not in ALLOWED:
#         raise HTTPException(400, "Неподдържан тип изображение")
#     try:
#         base64.b64decode(body.image_base64, validate=True)
#     except RuntimeError:
#         raise HTTPException(400, "Невалиден Base64")
#     return {"result": await ask_gemini(body.image_base64, body.mime_type)}


# Вариант 2: качване на файл (multipart)
@router.post("/analyze")
async def analyze_upload(image: Annotated[UploadFile, File()]):
    if image.content_type not in ALLOWED:
        raise HTTPException(400, "Неподдържан тип изображение")
    raw = await image.read()
    b64 = base64.b64encode(raw).decode("ascii")
    return {"result": await ask_gemini(b64, image.content_type)}


@router.post("/analyze")
async def analize_upload_by_promot(image: Annotated[UploadFile, File()], prompt: str):
    if image.content_type not in ALLOWED:
        raise HTTPException(400, "Неподдържан тип изображение")
    raw = await image.read()
    b64 = base64.b64encode(raw).decode("ascii")
    return {"result": await ask_gemini(b64, image.content_type, prompt=prompt)}
