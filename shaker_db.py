import sqlite3
import json

DB_NAME = "shaker.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Таблица коктейлей
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Cocktails (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            alcohol TEXT NOT NULL,
            taste TEXT,
            instruction TEXT,
            ingredients TEXT
        )
    """)
    conn.commit()
    conn.close()

def load_from_json(json_file="cocktails.json"):
    conn = get_connection()
    cursor = conn.cursor()

    with open(json_file, "r") as f:
        cocktails = json.load(f)

    for c in cocktails:
        cursor.execute("""
            INSERT INTO Cocktails (name, alcohol, taste, instruction, ingredients)
            VALUES (?, ?, ?, ?, ?)
        """, (c["name"], c["alcohol"], c["taste"], c["instruction"], json.dumps(c["ingredients"])))

    conn.commit()
    conn.close()