import sqlite3
from pathlib import Path


def sqlite_path_from_url(database_url: str) -> Path:
    if not database_url.startswith("sqlite:///"):
        raise ValueError("Only sqlite:/// database URLs are supported for the MVP")
    return Path(database_url.replace("sqlite:///", "", 1))


def init_database(database_url: str) -> None:
    db_path = sqlite_path_from_url(database_url)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(db_path) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_email TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()


def save_chat_message(database_url: str, user_email: str, role: str, content: str) -> None:
    db_path = sqlite_path_from_url(database_url)
    with sqlite3.connect(db_path) as connection:
        connection.execute(
            "INSERT INTO chat_messages (user_email, role, content) VALUES (?, ?, ?)",
            (user_email, role, content),
        )
        connection.commit()
