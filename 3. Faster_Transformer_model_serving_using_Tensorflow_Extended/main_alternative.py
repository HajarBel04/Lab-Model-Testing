from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline
import uvicorn

class DataModel(BaseModel):
    text: str

app = FastAPI(title="Sentiment Analysis API - Alternative to TFX")

# Charger le modèle de sentiment directement
print("Chargement du modèle de sentiment...")
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)
print("✅ Modèle chargé!")

@app.get("/")
async def root():
    return {
        "message": "Sentiment Analysis API", 
        "status": "running",
        "note": "Alternative to TFX (Apple Silicon compatible)"
    }

@app.post("/sentiment")
async def sentiment_analysis(input_data: DataModel):
    result = sentiment_pipeline(input_data.text)[0]
    
    # Convertir POSITIVE/NEGATIVE pour correspondre au format attendu
    sentiment = "POSITIVE" if result["label"] == "POSITIVE" else "NEGATIVE"
    
    return {
        "sentiment": sentiment,
        "confidence": round(result["score"], 4)
    }

if __name__ == '__main__':
    uvicorn.run('main_alternative:app', host='0.0.0.0', port=8000, workers=1)