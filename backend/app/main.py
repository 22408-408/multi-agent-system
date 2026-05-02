from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Multi Agent System")

app.include_router(router)

@app.get("/")
def root():
    return {"status": "running"}
