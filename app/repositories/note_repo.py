from sqlalchemy.orm import Session
from app.models import Note

class NoteRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_for_user(self, title: str, content: str, user_id: int):
        note = Note(title=title, content=content, user_id=user_id)
        self.db.add(note)
        self.db.commit()
        self.db.refresh(note)
        return note

    def list_for_user(self, user_id: int):
        return self.db.query(Note).filter(Note.user_id == user_id).all()
