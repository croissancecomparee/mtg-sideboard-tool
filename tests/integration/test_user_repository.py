from app.models.user import User
from app.repositories import user_repository

def test_get_user_by_email(session):
    user = User(
        email="jace@example.com",
        first_name="Jace",
        last_name="Belleren",
        username="jace",
        address="Vryn",
        hashed_password="hashed_password"
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    result = user_repository.get_user_by_email(session, "jace@example.com")

    assert result is not None
    assert result.id == user.id
    assert result.email == "jace@example.com"

def test_get_user_by_email_not_found(session):
    result = user_repository.get_user_by_email(session, "unknown@example.com")