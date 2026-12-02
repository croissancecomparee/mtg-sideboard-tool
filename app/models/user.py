from sqlmodel import SQLModel, Field

class User(SQLModel, table=True):
    '''
    Classe utilisateur pour que l'utilisateur puisse accéder à son  historique
    '''
    id: int | None = Field(default=None, primary_key=True)
    email: str
    first_name: str
    last_name: str
    address: str