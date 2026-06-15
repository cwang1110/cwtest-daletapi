from app.intent import extract_title_id


def test_extract_title_id_from_supported_prompt() -> None:
    assert extract_title_id("Please give me the script content of title ID 1234") == 1234


def test_extract_title_id_from_compact_prompt() -> None:
    assert extract_title_id("title 9876") == 9876


def test_extract_title_id_returns_none_without_title() -> None:
    assert extract_title_id("show me recent stories") is None
