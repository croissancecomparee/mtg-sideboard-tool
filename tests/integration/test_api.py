from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_get_formats():
    response = client.get("/formats")
    assert response.status_code == 200
    assert response.json() == ["standard", "modern", "legacy", "vintage", "commander"]

def test_get_formats():
    response = client.get("/formats")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, dict)
    assert "standard" in data
    assert "modern" in data
    assert "legacy" in data

def test_generate_sideboard_matrix():
    decklist = """
    4 Fatal Push
    4 Counterspell
    4 Thoughtseize

    Sideboard:
    2 Toxic Deluge
    2 Surgical Extraction
    """

    response = client.post(
        "/generate",
        json={
            "decklist": decklist,
            "format": "modern"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) > 0
    assert data[0]["Card"] == "4 Fatal Push"
    assert "Boros Energy" in data[0]

def test_generate_invalid_format():
    decklist = """
    4 Fatal Push
    4 Counterspell
    4 Thoughtseize

    Sideboard:
    2 Toxic Deluge
    2 Surgical Extraction
    """

    response = client.post("/generate", json={"decklist": decklist, "format": "invalid_format"})
    print("response.json", response.json())

    assert response.status_code == 400