import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("student_data.db")

def connect_db():
    return sqlite3.connect(DB_PATH)

def create_tables():
    with connect_db() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS learning_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

def save_learning(topic, question, answer):
    with connect_db() as connection:
        connection.execute(
            "INSERT INTO learning_history (topic, question, answer) VALUES (?, ?, ?)",
            (topic, question, answer),
        )

def get_learning_history():
    with connect_db() as connection:
        return connection.execute(
            "SELECT id, topic, question, answer, created_at FROM learning_history ORDER BY id"
        ).fetchall()
