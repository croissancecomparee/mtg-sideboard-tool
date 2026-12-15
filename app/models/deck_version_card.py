from typing import Optional

from sqlalchemy import CheckConstraint, UniqueConstraint
from sqlmodel import SQLModel, Field, Relationship

class DeckVersionCard(SQLModel, table=True):
    __table_name__ = "deck_version_card"

    id: Optional[int] = Field (default=None, primary_key=True)

    deck_version_id: int = Field(
        foreign_key="deck_version.id",
        ondelete="CASCADE"
    )

    card_id: int = Field(
        foreign_key="card.id",
        ondelete="RESTRICT"
    )

    quantity: int

    # "mainboard" ou "sideboard"
    board_type: str

    deck_version: Optional["DeckVersion"] = Relationship(
        back_populates="cards"
    )

    card: Optional["Card"] = Relationship(
        back_populates="deck_versions"
    )

    __table_args__ = (
        UniqueConstraint(
            "deck_version_id",
            "card_id",
            "board_type",
            name="uq_deck_version_card_board"
        ),
        CheckConstraint(
            "quantity > 0",
            name="ck_deck_version_card_quantity_positive",
        ),
        CheckConstraint(
            "board_type IN ('mainboard', 'sideboard')",
            name="ck_deck_version_card_board_type",
        ),
    )

    