from typing import Optional

from sqlmodel import SQLModel, Field, Relationship

class Card(SQLModel, table=True):
    __tablename__ = "card"

    id: Optional[int] = Field(default=None, primary_key=True)

    # Nom officiel anglais de la carte
    name: str = Field(unique=True, index=True)

    # Identifiant Scryfall, à renseigner plus tard
    scryfall_id: Optional[str] = Field(
        default=None,
        unique=True,
        index=True
    )

    deck_versions: list["DeckVersionCard"] = Relationship(
        back_populates="card"
    )

    sideboard_entries: list["SideboardEntry"] = Relationship(
        back_populates="card"
    )
