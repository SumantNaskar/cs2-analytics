from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from app.api.ingest import router as ingest_router
from app.api.matches import router as matches_router
from app.api.me import router as me_router
from app.api.auth import router as auth_router
from app.api.deps import get_db

app = FastAPI()

# CORS MUST BE FIRST
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/db-check")
def db_check(db: Session = Depends(get_db)):
    return {"db": "connected"}

# routers AFTER middleware
app.include_router(ingest_router)
app.include_router(matches_router)
app.include_router(me_router)
app.include_router(auth_router)