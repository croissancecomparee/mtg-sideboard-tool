import pytest
from pydantic import ValidationError

from app.schemas.user import (
    UserCreate,
    UserRead,
    UserLogin,
    UserUpdate
)

def test_user_create_valid():
    user = UserCreate(
        email="jace@example.com",
        first_name="Jace",
        last_name="Belleren",
        username="jace",
        address="Vryn",
        password="SuperPassword123!"
    )

    assert user.email == "jace@example.com"
    assert user.username == "jace"
    assert user.password == "SuperPassword123!"

def test_user_create_missing_required_field():
    with pytest.raises(ValidationError):
        UserCreate(
            email="jace@example.com",
            first_name="Jace",
            last_name="Belleren",
            user_name="jace",
            address="Vryn",
            # password manquant
        )

def test_user_read_valid():
    user = UserRead(
        id=1,
        email="jace@example.com",
        first_name="Jace",
        last_name="Belleren",
        username="jace",
        address="Vryn"
    )

    assert user.id == 1
    assert user.email == "jace@example.com"

def test_user_read_missing_id():
    with pytest.raises(ValidationError):
        UserRead(
            email="jace@example.com",
            first_name="Jace",
            last_name="Belleren",
            username="jace",
            address="Vryn"
        )


def test_user_login_valid():
    login = UserLogin(
        username="jace",
        password="SuperPassword123!"
    )

    assert login.username == "jace"
    assert login.password == "SuperPassword123!"


def test_user_update_all_fields():
    update = UserUpdate(
        first_name="Jace",
        last_name="Beleren",
        username="jace2",
        address="Ravnica"
    )

    assert update.first_name == "Jace"
    assert update.last_name == "Beleren"
    assert update.username == "jace2"
    assert update.address == "Ravnica"


def test_user_update_partial():
    update = UserUpdate(username="jace2")

    assert update.username == "jace2"
    assert update.first_name is None
    assert update.last_name is None
    assert update.address is None


def test_user_update_empty():
    update = UserUpdate()

    assert update.first_name is None
    assert update.last_name is None
    assert update.username is None
    assert update.address is None