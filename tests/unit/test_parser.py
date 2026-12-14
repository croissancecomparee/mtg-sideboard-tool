from src.parser import parse_decklist, parse_decklist_text

def test_parse_decklist():
    decklist = """
    4 Fatal Push
    4 Counterspell
    4 Thoughtseize
    
    Sideboard:
    2 Toxic Deluge
    2 Surgical Extraction
    """

    deck = parse_decklist_text(decklist)

    assert len(deck["mainboard"]) == 3
    assert len(deck["sideboard"]) == 2

    assert deck["mainboard"][0]["name"] == "Fatal Push"
    assert deck["mainboard"][0]["quantity"] == 4

    assert deck["sideboard"][0]["name"] == "Toxic Deluge"
    assert deck["sideboard"][0]["quantity"] == 2

def test_parse_decklist_without_colon():
    decklist = """
    4 Fatal Push

    Sideboard
    2 Toxic Deluge
    """

    deck = parse_decklist_text(decklist)

    assert len(deck["mainboard"]) == 1
    assert len(deck["sideboard"]) == 1

def test_invalid_lines_are_ignored():
    decklist = """
    4 Fatal Push
    this is not a card
    2 Counterspell
    """

    deck = parse_decklist_text(decklist)

    assert len(deck["mainboard"]) == 2
    assert deck["mainboard"][0]["name"] == "Fatal Push"
    assert deck["mainboard"][1]["name"] == "Counterspell"