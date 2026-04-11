from sqlalchemy import Column, String, Text, DateTime
from app.database import Base
import datetime
import uuid

class Manuscript(Base):
    __tablename__ = "manuscripts"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow)

class Snapshot(Base):
    __tablename__ = "snapshots"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    manuscript_id = Column(String, nullable=False)
    message = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    commit_hash = Column(String) # change this when you add Git
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

