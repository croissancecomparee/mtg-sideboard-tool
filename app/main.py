from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.core.database import create_db_and_tables
from app.routes.user import router as user_router

from src.config_loader import load_formats_config
from src.parser import parse_decklist_text
from src.generator import generate_sideboard_matrix

app = FastAPI(title="MTG Sideboard Matrix Generator", description="API pour générer des matrices de sideboard pour Magic: The Gathering", version="0.2.0",)

class GenerateRequest(BaseModel):
    decklist: str
    format: str

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(user_router)

@app.get("/")
def home():
    return {"message": "Bienvenue sur l'API MTG Sideboard Matrix Generator. Utilisez les endpoints pour générer des matrices de sideboard."}

@app.get("/formats")
def get_formats():
    return load_formats_config()

@app.post("/generate")
def generate(request: GenerateRequest):
    print("inside generator", request)
    deck = parse_decklist_text(request.decklist)
    print("deck type", type(deck))

    try:
        matrix = generate_sideboard_matrix(deck, request.format)
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    print("matrix type", type(matrix))
    return matrix.fillna("").to_dict(orient="records")