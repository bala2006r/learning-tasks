from fastapi import FastAPI, HTTPException
from database import Base, engine, SessionLocal
from models import Note
from schemas import NoteData, NoteUpdate
app = FastAPI()

Base.metadata.create_all(bind=engine)
db = SessionLocal()

if db.query(Note).count() == 0:
    notes = [
        Note(
            title="Learn FastAPI",
            content="Understand routes and API requests."
        ),
        Note(
            title="Learn SQLAlchemy",
            content="Understand ORM and database operations."
        ),
        Note(
            title="Practice Python",
            content="Practice Python concepts every day."
        )
    ]

    db.add_all(notes)
    db.commit()
db.close()


@app.get("/")
def home():
    return {
        "message": "Database connected successfully"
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