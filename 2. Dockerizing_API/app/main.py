from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

class QADataModel(BaseModel):
    question: str
    context: str

app = FastAPI()

print("Chargement du modèle...")
model_name = 'distilbert-base-cased-distilled-squad'
model = pipeline(model=model_name, tokenizer=model_name, task='question-answering')
print("Modèle chargé!")

@app.get("/")
async def root():
    return {"message": "Dockerized QA API", "status": "running"}

@app.post("/question_answering")
async def qa(input_data: QADataModel):
    result = model(question=input_data.question, context=input_data.context)
    return {"answer": result["answer"]}