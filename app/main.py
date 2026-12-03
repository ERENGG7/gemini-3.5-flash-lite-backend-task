from dotenv import load_dotenv
from fastapi import FastAPI

from app.routers import gemini_image

load_dotenv()
app = FastAPI(title="Gemini AI Application")


@app.get("/")
def root():
    return "Gemini ai generating"


app.include_router(gemini_image.router)
