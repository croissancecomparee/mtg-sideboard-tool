from datetime import datetime, timezone
from typing import Optional

from sqlmodel import SQLModel, Field, Relationship

class Deck(SQLModel, table=True):
    __tablename__ = "deck"

    id: Optional[int] = Field(default=None, primary_key=True)

    user_id: int = Field(
        foreign_key="user.id",
        index=True,
        ondelete="CASCADE"
    )

    user: Optional["User"] = Relationship(
        back_populates="decks"
    )

    name: str = Field(index=True)

    # Identifiant du format provenant du JSON
    format_code: str

    created_at: datetime = Field(
        default_factory=lambda: datetime.nox(timezone.utc)
    )

    versions: list["DeckVersion"] = Relationship(
        back_populates="deck",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )