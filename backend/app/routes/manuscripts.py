from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Manuscript
from pydantic import BaseModel
import datetime

router = APIRouter()

class ManuscriptCreate(BaseModel):
    title: str

@router.post("/manuscripts")
def create_manuscript(manuscript: ManuscriptCreate, db: Session = Depends(get_db)):
    new_manuscript = Manuscript(title=manuscript.title)
    db.add(new_manuscript)
    db.commit()
    db.refresh(new_manuscript)
    return new_manuscript

@router.get("/manuscripts")
def list_manuscripts(db: Session = Depends(get_db)):
    manuscripts = db.query(Manuscript).all()
    return manuscripts

@router.get("/manuscripts/{manuscript_id}")
def get_manuscript(manuscript_id: str, db: Session = Depends(get_db)):
    manuscript = db.query(Manuscript).filter(Manuscript.id == manuscript_id).first()
    if not manuscript:
        raise HTTPException(status_code=404, detail="Manuscript not found")
    return manuscript