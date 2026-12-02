from sqlmodel import SQLModel

class UserCreate(SQLModel):
    email: str
    firstname: str
    last_name: str
    username: str
    address: str
    password: str

class UserRead(SQLModel):
    id: int
    email: str
    first_name: str
    last_name: str
    username: str
    address: str