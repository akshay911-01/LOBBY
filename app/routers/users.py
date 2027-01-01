
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.models.user import User

from app.schemas.user import UserResponse, UserCreate, UserLogin
from app.routers.auth import TokenResponse

from app.services.user_service import (
    get_user_from_db,
    create_user_in_db,
    authenticate_user
)

from app.core.security import (
    create_access_token,
    get_current_user
)


router = APIRouter()


# Get currently authenticated user
@router.get("/me", response_model=UserResponse)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return current_user


# Login
@router.post("/login", response_model=TokenResponse)
def login(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):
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

    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# Create user
@router.post("/", response_model=UserResponse, status_code=201)
def create_user_endpoint(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    new_user = create_user_in_db(db, user_data)
    return new_user


# Get user by ID
@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = get_user_from_db(db, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail=f"User with id {user_id} not found"
        )

    return user
