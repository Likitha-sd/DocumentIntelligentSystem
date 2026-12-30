import json
import sqlite3
from pathlib import Path

# Store database inside the project
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "outputs" / "receipts.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS receipts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            company TEXT,
            date TEXT,
            address TEXT,
            total REAL,
            validation TEXT,
            confidence TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

def save_receipt(filename, result):

    connection = get_connection()
    cursor = connection.cursor()

    fields = result["fields"]
    validation = result["validation"]
    confidence = result["confidence"]

    cursor.execute("""
        INSERT INTO receipts (
            filename,
            company,
            date,
            address,
            total,
            validation,
            confidence
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        filename,
        fields["company"],
        fields["date"],
        fields["address"],
        float(fields["total"]) if fields["total"] else None,
        json.dumps(validation),
        json.dumps(confidence)
    ))

    connection.commit()
    receipt_id = cursor.lastrowid
    connection.close()

    return receipt_id

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")