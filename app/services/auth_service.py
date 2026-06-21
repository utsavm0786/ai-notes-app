from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories.user_repo import UserRepository
from app.core.security import hash_password, verify_password, create_access_token
from app.schemas.user import UserCreate, UserLogin


def signup(user: UserCreate, db: Session):
    repo = UserRepository(db)
    existing = repo.get_by_username(user.username)

    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")

    hashed = hash_password(user.password)
    return repo.create(username=user.username, password=hashed)


def authenticate(user: UserLogin, db: Session):
    repo = UserRepository(db)
    db_user = repo.get_by_username(user.username)

    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=400, detail="Invalid username or password")

    token = create_access_token(data={"user_id": db_user.id})

    return {"access_token": token, "token_type": "bearer"}
