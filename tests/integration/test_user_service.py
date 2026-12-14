import pytest

from app.services.user_service import register_user
from app.schemas.user import UserCreate
from app.core.security import verify_password
from app.repositories import user_repository

def test_register_user_success(session):
    user_data = UserCreate(
        email="jace@example.com",
        first_name="Jace",
        last_name="Belleren",
        username="jace",
        address="Vryn",
        password="SuperPassword123!",
    )

    user = register_user(session, user_data)

    # On vérifie que l'utilisateur a été créé
    assert user.id is not None
    assert user.email == "jace@example.com"
    assert user.username == "jace"

    # On vérifie que le mot de passe n'est pas stocké en clair
    assert user.hashed_password != "SuperPassword123!"

    # On vérifie que le hash correspond au mot de passe
    assert verify_password(
        "SuperPassword123!",
        user.hashed_password
    )

