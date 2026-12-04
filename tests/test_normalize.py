from uzbek_speech.text.normalize import normalize_uzbek_text


def test_normalizes_whitespace_and_apostrophe_variants():
    assert normalize_uzbek_text("  O‘ZBEK	 tili  ") == "O'ZBEK tili"


def test_preserves_mixed_latin_and_cyrillic_text():
    assert normalize_uzbek_text("O'zbek тили") == "O'zbek тили"


def test_empty_or_whitespace_only_text_returns_empty_string():
    assert normalize_uzbek_text(" \n\t ") == ""
