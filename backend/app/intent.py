import re

TITLE_ID_PATTERN = re.compile(r"\btitle\s*(?:id)?\s*#?\s*(\d+)\b", re.IGNORECASE)


def extract_title_id(message: str) -> int | None:
    match = TITLE_ID_PATTERN.search(message)
    if not match:
        return None
    return int(match.group(1))
