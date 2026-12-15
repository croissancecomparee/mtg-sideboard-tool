from sqlmodel import Session, select
from app.models.deck import Deck


def get_deck_by_id(session: Session, deck_id: int):
    return session.get(Deck, deck_id)

def get_deck_by_id_for_user(
    session: Session,
    deck_id: int,
    user_id: int
):
    statement = select(Deck).where(
        Deck.id == deck_id,
        Deck.user_id == user_id
    )
    return session.exec(statement).first()

def get_deck_by_user(session: Session, user_id: int):
    statement = select(Deck).where(Deck.user_id == user_id)
    return session.exec(statement).all()

def create_deck(session: Session, deck: Deck):
    session.add(deck)
    session.commit()
    session.refresh(deck)

    return deck

def update_deck(session: Session, deck: Deck, update_data: dict):
    for key, value in update_data.items():
        setattr(deck, key, value)

    session.add(deck)
    session.commit()
    session.refresh(deck)

    return deck

def delete_deck(session: Session, deck: Deck):
    session.delete(deck)
    session.commit()