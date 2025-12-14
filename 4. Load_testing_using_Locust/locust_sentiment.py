from locust import HttpUser, task, between
from random import choice

class SentimentUser(HttpUser):
    wait_time = between(1, 2)
    
    # Textes de test
    test_texts = [
        {"text": "This movie is fantastic!"},
        {"text": "I loved this film!"},
        {"text": "This is terrible."},
        {"text": "Great performance!"},
        {"text": "Horrible experience."}
    ]
    
    @task
    def sentiment_analysis(self):
        payload = choice(self.test_texts)
        self.client.post("/sentiment", json=payload)