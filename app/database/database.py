import sqlite3
from pathlib import Path

# Project Root
BASE_DIR = Path(__file__).resolve().parents[2]

# Database Folder
DB_FOLDER = BASE_DIR / "database"

# Database File
DB_PATH = DB_FOLDER / "forensic.db"


class Database:

    def __init__(self):
        DB_FOLDER.mkdir(exist_ok=True)

    def connect(self):
        connection = sqlite3.connect(DB_PATH)
        return connection