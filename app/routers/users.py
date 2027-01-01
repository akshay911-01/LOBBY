from fastapi import APIRouter, Depends, HTTPException
from app.services.user_service import get_user_from_db, create_user_in_db
from app.schemas.user import UserResponse ,UserCreate
from app.database.dependencies import get_db
from sqlalchemy.orm import Session
from app.schemas.user import UserLogin
from app.services.user_service import authenticate_user
router=APIRouter()

@router.get("/{user_id}",response_model=UserResponse)
def get_user(user_id : int, db : Session = Depends(get_db)):
    user =  get_user_from_db(db, user_id)
    if user is None:
        raise HTTPException (
            status_code =  404 , 
            detail = f"User with id {user_id} not found"
        )
    return user


@router.post("/",response_model=UserResponse,status_code=201)
def create_user_endpoint(user_data : UserCreate , db : Session = Depends(get_db)):
    new_user = create_user_in_db(db, user_data)
    return new_user

@router.post("/login", response_model=UserResponse)
def login(user_data: UserLogin, db: Session = Depends(get_db)):

    user = authenticate_user(
        db,
        user_data.email,
        user_data.password
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    return user