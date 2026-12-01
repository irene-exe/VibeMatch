import main.sticker as sticker

# testing: python -m pytest -v

def test_matching_tag(monkeypatch, capsys):
    stickers = [
        {"id": "happy-cat", "tags": ["happy", "excited"]},
        {"id": "sleepy-dog", "tags": ["tired", "sleepy"]},
    ]
    monkeypatch.setattr(sticker, "data", stickers)

    sticker.recommendation({"i", "am", "happy"})

    output = capsys.readouterr().out
    assert "happy-cat" in output
    assert "sleepy-dog" not in output


def test_empty_message(monkeypatch, capsys):
    stickers = [
        {"id": "happy-cat", "tags": ["happy", "excited"]}
    ]
    monkeypatch.setattr(sticker, "data", stickers)

    sticker.recommendation(set())

    output = capsys.readouterr().out
    assert output == ""
    
    