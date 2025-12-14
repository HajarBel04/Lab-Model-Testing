from locust import HttpUser, task, between
from random import choice

class QAUser(HttpUser):
    wait_time = between(1, 2)
    
    # Questions de test
    test_questions = [
        {
            "question": "What is machine learning?",
            "context": "Machine learning is a method of data analysis that automates analytical model building."
        },
        {
            "question": "What is deep learning?",
            "context": "Deep learning is part of machine learning based on artificial neural networks."
        },
        {
            "question": "What is AI?",
            "context": "Artificial Intelligence is the simulation of human intelligence by machines."
        }
    ]
    
    @task
    def question_answering(self):
        payload = choice(self.test_questions)
        self.client.post("/question_answering", json=payload)