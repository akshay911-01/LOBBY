from fastapi import APIRouter, HTTPException
from app.services.user_service import get_user_from_db, create_user_in_db
from app.schemas.user import Userresponse ,UserCreate

router=APIRouter()

@router.get("/{user_id}",response_model=Userresponse)
def get_user(user_id : int):
    user =  get_user_from_db(user_id)
    if user is None:
        raise HTTPException (
            status_code =  404 , 
            detail = f"User with id {user_id} not found"
        )
    return user


@router.post("/",response_model=Userresponse,status_code=201)
def create_user_endpoint(user_data : UserCreate):
    new_user = create_user_in_db(user_data)
    return new_user