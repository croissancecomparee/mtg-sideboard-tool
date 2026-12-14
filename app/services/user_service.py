from sqlmodel import Session

from app.core.security import hash_password
from app.models.user import User
from app.schemas.user import UserCreate
from app.repositories import user_repository

def prepare_user(user_data):
    user = User(
        email=user_data.email,
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        username=user_data.username,
        address=user_data.address,
        hashed_password=hash_password(user_data.password)
    )

    return user

def register_user(
    session: Session,
    user_data: UserCreate,
):
    existing_user = user_repository.get_user_by_email(
        session,
        user_data.email
    )

    if existing_user:
        raise ValueError("Email already registered")

    user = prepare_user(user_data=user_data)

    return user_repository.create_user(session, user)