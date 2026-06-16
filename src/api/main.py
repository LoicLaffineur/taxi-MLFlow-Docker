Objectif : exposer ton modèle en production.

Dans src/api/main.py :

Endpoints :

POST /predict

GET /health

GET /metrics (monitoring simple)

La prédiction utilise le modèle MLflow ou un pickle.