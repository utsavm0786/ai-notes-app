from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies.db import get_db
from app.dependencies.auth import get_current_user
from app.models import Note
from app.schemas import NoteCreate, NoteResponse
from app.services.note_service import (
    create_note_for_user,
    list_notes_for_user,
    get_note_for_user,
    update_note_for_user,
    delete_note_for_user,
)

router = APIRouter()

@router.post("/notes", response_model=NoteResponse)
def create_note(
    note: NoteCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return create_note_for_user(note, current_user.id, db)


@router.get("/notes", response_model=list[NoteResponse])
def get_notes(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return list_notes_for_user(current_user.id, db)


@router.get("/notes/{note_id}", response_model=NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    note = get_note_for_user(note_id, current_user.id, db)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.put("/notes/{note_id}", response_model=NoteResponse)
def update_note(note_id: int, updated_note: NoteCreate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return update_note_for_user(note_id, updated_note, current_user.id, db)


@router.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return delete_note_for_user(note_id, current_user.id, db)
