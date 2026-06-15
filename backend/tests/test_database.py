from app.database import sqlite_path_from_url


def test_sqlite_path_from_url() -> None:
    assert sqlite_path_from_url("sqlite:///./data/app.db").parts[-2:] == ("data", "app.db")
