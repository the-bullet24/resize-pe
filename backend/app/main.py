from fastapi import FastAPI
from app.api.v1 import students, photos

app = FastAPI()

app.include_router(students.router, prefix="/api/v1/students", tags=["students"])
app.include_router(photos.router, prefix="/api/v1/photos", tags=["photos"])

@app.get("/")
def root():
    return {"message": "Backend running with FastAPI 🚀"}
