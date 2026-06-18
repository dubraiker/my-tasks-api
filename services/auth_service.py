from fastapi import (
    HTTPException,
    status
)

from models.user_model import User
from repositories.user_respository import UserRepository
from schemas.user_schema import (
    UserCreate,
    LoginRequest,
    Token
)

from utils.security import (
    hash_password,
    verify_password,
    create_access_token
)


class AuthService:

    def __init__(self, db):
        self.user_repository = UserRepository(db)

    def register(
        self,
        user: UserCreate
    ):

        existing_user = (
            self.user_repository
            .get_user_by_email(user.email)
        )

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="El email ya existe"
            )

        new_user = User(
            email=user.email,
            full_name=user.full_name,
            hashed_password=hash_password(
                user.password
            )
        )

        return self.user_repository.create(
            new_user
        )

    def login(
        self,
        data: LoginRequest
    ):

        user = (
            self.user_repository
            .get_user_by_email(data.email)
        )

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Credenciales inválidas"
            )

        if not verify_password(
            data.password,
            user.hashed_password
        ):
            raise HTTPException(
                status_code=401,
                detail="Credenciales inválidas"
            )

        token = create_access_token(
            {
                "sub": str(user.id)
            }
        )

        return Token(
            access_token=token
        )