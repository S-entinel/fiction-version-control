from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app import models
from app.routes import manuscripts, snapshots

app = FastAPI(title="Fiction Version Control")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(manuscripts.router)
app.include_router(snapshots.router)

@app.get("/")
def root():
    return {"message": "Fiction Version Control API is running"}