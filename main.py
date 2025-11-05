from fastapi import FastAPI
from app.routers import routes

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Legal Documents Search & Summarize API", "version": "1"}
app.include_router(routes.router, prefix="/api")

