
from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.schemas.deck import DeckCreate, DeckRead, DeckUpdate
from app.models.user import User
from app.core.database import get_session
from app.core.auth import get_current_user
from app.services.deck_service import create_deck

router = APIRouter()


@router.post("/", response_model=DeckRead)
def create_deck_endpoint(
    deck_data: DeckCreate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    return create_deck(
        session=session,
        deck_data=deck_data,
        user_id=current_user.id
    )

@router.patch("/{deck_id}", response_model=DeckRead)
def update_deck_endpoint(
    deck_id: int,
    deck_data: DeckUpdate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    deck = update_deck(
        session=session,
        deck_id=deck_id,
        user_id=current_user.id,
        deck_data=deck_data
    )

    if deck is None:
        raise HTTPException(
            status_code=404,
            detail="Deck not found"
        )

    return deck
