from fastapi import FastAPI

from app.config import DATABASE_URL, JWT_SECRET

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}
