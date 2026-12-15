from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import UniqueConstraint
from sqlmodel import SQLModel, Field, Relationship

class DeckVersion(SQLModel, table=True):
    __tablename__ = "deck_version"

    id: Optional[int] = Field(default=None, primary_key=True)

    deck_id: int = Field(
        foreign_key="deck.id",
        index=True,
        ondelete="CASCADE"
    )

    version_number: int

    description: Optional[str] = None

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    deck:Optional["Deck"] = Relationship(
        back_populates="versions"
    )

    cards: list["DeckVersionCard"] = Relationship(
        back_populates="deck_version",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )

    sideboard_plans: list["SideboardPlan"] = Relationship(
        back_populates="deck_version",
        sa_relationship_kwargs={"cascade": "all, delete-oprhan"}
    )

    __table_args__ = (
        # Une seule version 1, 2, 3... par deck
        # (combinaison deck_id + version_number unique)
            UniqueConstraint(
            "deck_id",
            "version_number",
            name="uq_deck_version_number"
        )
    )