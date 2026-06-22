from fastapi import FastAPI
from app.routes.video import router as video_router

app = FastAPI(
    title="YouTube RAG API",
    version="1.0"
)

app.include_router(video_router)


@app.get("/")
def home():
    return {
        "message": "YouTube RAG API running"
    }