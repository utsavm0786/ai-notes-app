from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.repositories.note_repo import NoteRepository
from app.models import Note


def create_note_for_user(note_in, user_id: int, db: Session):
    repo = NoteRepository(db)
    return repo.create_for_user(title=note_in.title, content=note_in.content, user_id=user_id)


def list_notes_for_user(user_id: int, db: Session):
    repo = NoteRepository(db)
    return repo.list_for_user(user_id)


def get_note_for_user(note_id: int, user_id: int, db: Session):
    note = db.query(Note).filter(Note.id == note_id, Note.user_id == user_id).first()
    return note


def update_note_for_user(note_id: int, note_in, user_id: int, db: Session):
    note = db.query(Note).filter(Note.id == note_id, Note.user_id == user_id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    note.title = note_in.title
    note.content = note_in.content
    db.commit()
    db.refresh(note)
    return note


def delete_note_for_user(note_id: int, user_id: int, db: Session):
    note = db.query(Note).filter(Note.id == note_id, Note.user_id == user_id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(note)
    db.commit()
    return {"message": "Deleted"}
