from sqlalchemy.orm  import Session
from app.db.models.user import User 
from app.schemas.user import UserCreate
from app.core.security import hash_password, verify_password, create_access_token


def create_user(db:Session, user_in: UserCreate):
    db_user = User(username=user_in.username, hashed_password=hash_password(user_in.password))
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def authenticate_user(db:Session, username:str, password:str):
    user = db.query(User).filter(User.username==username).first()
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user

