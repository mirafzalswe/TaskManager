from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.user import UserCreate,UserOut
from app.services.auth_service import create_user
from app.db.models.user import User

router = APIRouter()


@router.post("/", response_model=UserOut)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    # Check for duplicate username
    existing = db.query(User).filter(User.username == user_in.username).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already taken",
        )
    return create_user(db, user_in)
