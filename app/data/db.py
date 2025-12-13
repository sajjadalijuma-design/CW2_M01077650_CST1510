# Connect to and close the database

import sqlite3
from pathlib import Path

DATA_DIR = Path("DATA")
DB_PATH = Path("DATA") / "intelligence_platform.db"

# Create DATA folder if it doesn't exist
DATA_DIR.mkdir(parents=True, exist_ok=True)

print("Imports successful!")
print(f" DATA folder: {DATA_DIR.resolve()}")
print(f" Database will be created at: {DB_PATH.resolve()}")

def connect_database(db_path=DB_PATH):
    """
    Connect to the SQLite database.
    """
    sqlite3.connect(str(db_path))
    return sqlite3.connect(str(db_path))
