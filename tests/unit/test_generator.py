import pytest

from src.generator import generate_sideboard_matrix


def test_generate_sideboard_matrix():
    deck = {
        "mainboard": [
            {"name": "Fatal Push", "quantity": 4},
            {"name": "Counterspell", "quantity": 4},
        ],
        "sideboard": [
            {"name": "Toxic Deluge", "quantity": 2},
        ],
    }
    matrix = generate_sideboard_matrix(deck, "modern")

    assert "Card" in matrix.columns
    assert "Boros Energy" in matrix.columns

    assert matrix.iloc[0]["Card"] == "4 Fatal Push"
    assert matrix.iloc[1]["Card"] == "4 Counterspell"

    assert matrix.iloc[2]["Card"] == "SIDEBOARD"
    assert matrix.iloc[3]["Card"] == "2 Toxic Deluge"

def test_generate_invalid_format():
    deck = {
        "mainboard": [
            {"name": "Fatal Push", "quantity": 4},
        ],
        "sideboard": []
    }

    with pytest.raises(ValueError, match="Format inconnu"):
        generate_sideboard_matrix(deck, "invalid_format")

