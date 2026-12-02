from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.schemas.user import UserCreate, UserRead
from app.services.user_service import register_user
from app.dependencies.database import get_session

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=UserRead)
def create_user(user_data: UserCreate,
                session: Session= Depends(get_session)):
    try:
        return register_user(session, user_data)
    except ValueError as error:
        raise HTTPException(stats_code=409, detail=str(error))