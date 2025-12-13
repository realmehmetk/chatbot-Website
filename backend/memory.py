import os
import json
import sqlite3
from datetime import datetime
from pathlib import Path

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

MEMORY_JSON = DATA_DIR / "ege.json"
DB_FILE = DATA_DIR / "egechatbot.db"


class MemoryManager:
    def __init__(self):
        self._create_table()

    def _get_connection(self):
        return sqlite3.connect(DB_FILE)

    def _create_table(self):
        with self._get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS conversations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    model TEXT,
                    user_input TEXT,
                    chatbot_response TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def save_conversation(self, model: str, user_input: str, chatbot_response: str):
        self._save_to_db(model, user_input, chatbot_response)
        self._save_to_json(model, user_input, chatbot_response)

    def _save_to_db(self, model, user_input, chatbot_response):
        with self._get_connection() as conn:
            conn.execute("""
                INSERT INTO conversations (model, user_input, chatbot_response)
                VALUES (?, ?, ?)
            """, (model, user_input, chatbot_response))

    def _save_to_json(self, model, user_input, chatbot_response):
        memory = self.load_memory()
        memory.append({
            "timestamp": datetime.utcnow().isoformat(),
            "model": model,
            "user_input": user_input,
            "chatbot_response": chatbot_response
        })

        with open(MEMORY_JSON, "w", encoding="utf-8") as f:
            json.dump(memory, f, ensure_ascii=False, indent=2)

    def load_memory(self):
        if not MEMORY_JSON.exists():
            return []

        try:
            with open(MEMORY_JSON, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []

    def get_all_conversations(self):
        with self._get_connection() as conn:
            cursor = conn.execute("SELECT * FROM conversations")
            return cursor.fetchall()
