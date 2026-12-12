import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

from api.model import model, predict  # noqa: E402
from api.schemas import PredictionRequest, PredictionResponse  # noqa: E402

RAG_ENABLED = os.getenv("RAG_ENABLED", "0") == "1"


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.rag = None
    if RAG_ENABLED:
        from rag.generate import RagPipeline
        app.state.rag = RagPipeline()
    yield


app = FastAPI(title="Sentiment API", lifespan=lifespan)
if RAG_ENABLED:
    from api.rag_router import router as rag_router
    app.include_router(rag_router)

@app.get("/health")
def health():
    return {
        "status": "OK",
        "model": "tfidf-logreg (TP2, models/sentiment.joblib)",
        "model_loaded": model is not None,
    }

@app.post("/predict", response_model=PredictionResponse)
def predict_endpoint(request: PredictionRequest):
    result = predict(request.text)
    return {
        "text": request.text,
        "label": result["label"],
        "score": result["score"]
    }