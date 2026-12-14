import pytest

from sqlmodel import SQLModel, Session, create_engine
from sqlalchemy.pool import StaticPool

from app.models.user import User

@pytest.fixture
def session():
    engine = create_engine(
        # Cela crée une base SQLite en mémoire, qui n'est pas stockée dans un fichier.
        "sqlite://",
        connect_args={"check_same_thread": False},
        # StaticPool permet de conserver la même connexion SQLite en mémoire lorsque plusieurs accès utilisent le même moteur.
        poolclass=StaticPool,
    )

    # On crée les tables nécessaires avant les tests.
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    SQLModel.metadata.drop_all(engine)
    engine.dispose()