from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate
from sqlalchemy.exc import IntegrityError
from  fastapi import HTTPException
from app.core.security import hash_password

def get_user_from_db(db: Session, user_id: int):
    return db.get(User, user_id)    

def create_user_in_db(db: Session, user: UserCreate):
    new_user= User(
        username = user.username,
        email = user.email,
        password_hash = hash_password(user.password),
        is_online = False
    )
    db.add(new_user)
    try:
        db.commit()
        db.refresh(new_user)
    except IntegrityError:
        db.rollback()
    
      
        raise HTTPException(
            status_code=409,
            detail=f"User with email {user.email} already exists."
        )


  

    return new_user

