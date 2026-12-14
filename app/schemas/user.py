from sqlmodel import SQLModel

class UserCreate(SQLModel):
    email: str
    first_name: str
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

class UserLogin(SQLModel):
    username: str
    password: str

class UserUpdate(SQLModel):
    first_name: str | None = None
    last_name: str | None = None
    username: str | None = None
    address: str | None = None