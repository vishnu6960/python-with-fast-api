from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)


# CREATE NOTE
@router.post("/", response_model=schemas.NoteResponse)
def create_note(note: schemas.NoteCreate, db: Session = Depends(get_db)):

    new_note = models.Note(
        title=note.title,
        content=note.content,
        category=note.category
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note


# GET ALL NOTES
@router.get("/", response_model=list[schemas.NoteResponse])
def get_notes(db: Session = Depends(get_db)):

    notes = db.query(models.Note).all()

    return notes


# GET NOTE BY ID
@router.get("/{note_id}", response_model=schemas.NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db)):

    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


# UPDATE NOTE
@router.put("/{note_id}", response_model=schemas.NoteResponse)
def update_note(note_id: int, updated_note: schemas.NoteCreate, db: Session = Depends(get_db)):

    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    note.title = updated_note.title
    note.content = updated_note.content
    note.category = updated_note.category

    db.commit()
    db.refresh(note)

    return note


# DELETE NOTE
@router.delete("/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):

    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    db.delete(note)
    db.commit()

    return {
        "message": "Note deleted successfully"
    }