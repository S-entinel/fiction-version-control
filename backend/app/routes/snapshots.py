from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Manuscript, Snapshot
from pydantic import BaseModel
import datetime

router = APIRouter()

class SnapshotCreate(BaseModel):
    message: str
    content: str

@router.post("/manuscripts/{manuscript_id}/snapshots")
def create_snapshot(manuscript_id: str, snapshot: SnapshotCreate, db: Session = Depends(get_db)):
    manuscript = db.query(Manuscript).filter(Manuscript.id == manuscript_id).first()
    if not manuscript:
        raise HTTPException(status_code=404, detail="Manuscript not found")

    new_snapshot = Snapshot(
        manuscript_id=manuscript_id,
        message=snapshot.message,
        content=snapshot.content
    )
    db.add(new_snapshot)

    manuscript.updated_at = datetime.datetime.utcnow()

    db.commit()
    db.refresh(new_snapshot)
    return new_snapshot

@router.get("/manuscripts/{manuscript_id}/snapshots")
def list_snapshots(manuscript_id: str, db: Session = Depends(get_db)):
    manuscript = db.query(Manuscript).filter(Manuscript.id == manuscript_id).first()
    if not manuscript:
        raise HTTPException(status_code=404, detail="Manuscript not found")

    snapshots = db.query(Snapshot).filter(
        Snapshot.manuscript_id == manuscript_id
    ).order_by(Snapshot.created_at.desc()).all()
    return snapshots

@router.get("/manuscripts/{manuscript_id}/snapshots/{snapshot_id}")
def get_snapshot(manuscript_id: str, snapshot_id: str, db: Session = Depends(get_db)):
    snapshot = db.query(Snapshot).filter(
        Snapshot.id == snapshot_id,
        Snapshot.manuscript_id == manuscript_id
    ).first()
    if not snapshot:
        raise HTTPException(status_code=404, detail="Snapshot not found")
    return snapshot