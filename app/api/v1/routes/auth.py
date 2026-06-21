from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies.db import get_db
from app.services.auth_service import signup as signup_service, authenticate as authenticate_service
from app.models import User
from app.schemas import UserCreate, UserResponse, UserLogin, Token

router = APIRouter()

@router.post("/signup", response_model=UserResponse)
def signup(user: UserCreate, db: Session = Depends(get_db)):
    return signup_service(user, db)


@router.post("/login", response_model=Token)
def login(user: UserLogin, db: Session = Depends(get_db)):
    return authenticate_service(user, db)
