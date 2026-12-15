from app.models.deck import Deck
from app.schemas.deck import DeckCreate
from app.repositories import deck_repository

def create_deck(
    session,
    deck_data: DeckCreate,
    user_id: int
):
    deck = Deck(
        **deck_data.model_dump(),
        user_id=user_id
    )

    return deck_repository.create_deck(session, deck)