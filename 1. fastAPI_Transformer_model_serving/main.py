import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

# 1. Modèle de données Pydantic
class QADataModel(BaseModel):
    question: str
    context: str

# Créer l'instance FastAPI
app = FastAPI(title="Question Answering API")

# 2. Charger le modèle pré-entrainé
from transformers import pipeline
print("Chargement du modèle...")
model_name = 'distilbert-base-cased-distilled-squad'
model = pipeline(model=model_name, tokenizer=model_name, task='question-answering')
print("Modèle chargé avec succès!")

# Endpoint racine (pour éviter "Not Found")
@app.get("/")
async def root():
    return {"message": "API Question Answering avec DistilBERT", "status": "running"}

# 3. Endpoint pour les questions-réponses
@app.post("/question_answering")
async def qa(input_data: QADataModel):
    result = model(question=input_data.question, context=input_data.context)
    return {"answer": result["answer"]}

# 4. Démarrer le serveur avec uvicorn
if __name__ == '__main__':
    uvicorn.run('main:app', host='0.0.0.0', port=8000, workers=1)