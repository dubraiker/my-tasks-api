from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from config.database import get_db
from schemas.user_schema import (
    UserCreate,
    UserResponse,
    LoginRequest,
    Token
)
from services.auth_service import AuthService

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register(
    data: UserCreate,
    db: Session = Depends(get_db)
):
    service = AuthService(db)
    return service.register(data)


@router.post(
    "/login",
    response_model=Token
)
def login(
    data: LoginRequest,
    db: Session = Depends(get_db)
):
    service = AuthService(db)
    return service.login(data)