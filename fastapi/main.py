# pip install FastAPI uvicorn
# start command uvicorn main:app --port 8000
from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def get_user():
    return {'id': 1, 'name': 'Chevy Chase'}