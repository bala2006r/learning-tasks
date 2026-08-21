from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
from typing import Optional

app = FastAPI()

DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

Base = declarative_base()

class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(String)
    created_at = Column(DateTime, default=datetime.now)

Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(
    autocommit=False,
    bind=engine
)

class NoteData(BaseModel):
    title: str = Field(min_length=1)
    content: str = Field(min_length=1)

class NoteUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1)
    content: Optional[str] = Field(default=None, min_length=1)

@app.get("/")
def home():
    return {
        "Info": "Database connected and running"
    }

@app.post("/notes")
def create_note(note: NoteData):
    db = SessionLocal()
    new_note = Note(
        title=note.title,
        content=note.content
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    db.close()

    return {
        "message": "Note created successfully",
        "note": new_note
    }


@app.get("/notes")
def get_notes():

    db = SessionLocal()

    notes = db.query(Note).all()

    db.close()

    return notes

@app.get("/notes/{note_id}")
def get_note(note_id: int):

    if note_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Note ID must be greater than 0"
        )
    db = SessionLocal()
    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    db.close()

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note

@app.put("/notes/{note_id}")
def update_note(note_id: int, updated_note: NoteData):

    if note_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Note ID must be greater than 0"
        )

    db = SessionLocal()

    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    if not note:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Not found"
        )

    note.title = updated_note.title
    note.content = updated_note.content

    db.commit()
    db.refresh(note)
    db.close()

    return {
        "message": "Note updated successfully",
        "note": note
    }


@app.patch("/notes/{note_id}")
def update_note(note_id: int, updated_note: NoteUpdate):

    if note_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Note ID must be greater than 0"
        )

    db = SessionLocal()

    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    if not note:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    if updated_note.title is not None:
        note.title = updated_note.title

    if updated_note.content is not None:
        note.content = updated_note.content

    db.commit()
    db.refresh(note)

    db.close()

    return {
        "message": "Note updated successfully",
        "note": note
    }

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):

    if note_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Note ID must be greater than 0"
        )

    db = SessionLocal()

    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    if not note:
        db.close()

        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    db.delete(note)
    db.commit()

    db.close()

    return {
        "message": "Note deleted successfully"
    }