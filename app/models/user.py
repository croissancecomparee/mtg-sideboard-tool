from sqlmodel import SQLModel, Field

class User(SQLModel, table=True):
    '''
    Classe utilisateur pour que l'utilisateur puisse accéder à son  historique
    '''
    __tablename__ = "user"

    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    first_name: str
    last_name: str
    username: str
    address: str
    hashed_password: str
