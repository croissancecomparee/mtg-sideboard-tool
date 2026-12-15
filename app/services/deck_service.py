from app.models.deck import Deck
from app.schemas.deck import DeckCreate, DeckUpdate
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

def update_deck(
    session,
    deck_id: int,
    user_id: int,
    deck_data: DeckUpdate
):
    deck = deck_repository.get_deck_by_id_for_user(
        session=session,
        deck_id=deck_id,
        user_id=user_id
    )

    if deck is None:
        return None

    update_data = deck_data.model_dump(exclude_unset=True)

    return deck_repository.update_deck(
        session=session,
        deck=deck,
        update_data=update_data
    )