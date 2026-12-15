from sqlmodel import SQLModel

class DeckCreate(SQLModel):
    name: str
    # Identifiant du format provenant du JSON
    format_code: str

class DeckUpdate(SQLModel):
    name: str | None = None
    format_code: str | None = None

class DeckRead(SQLModel):
    id: int
    name: str
    format_code: str
    user_id: int