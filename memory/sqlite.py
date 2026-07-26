# memory/sqlite.py

import sqlite3
from typing import Dict, Any, List

class SQLiteMemory:
    def __init__(self, db_path: str = "database/jarvis.db"):
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS knowledge (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT UNIQUE,
                details TEXT,
                confidence REAL
            )
        """)
        conn.commit()
        conn.close()

    def store_knowledge(self, topic: str, details: str, confidence: float):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT OR REPLACE INTO knowledge (topic, details, confidence)
            VALUES (?, ?, ?)
        """, (topic, details, confidence))
        conn.commit()
        conn.close()

    def get_knowledge(self, topic: str) -> Dict[str, Any]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT details, confidence FROM knowledge WHERE topic = ?", (topic,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return {"details": row[0], "confidence": row[1]}
        return {}
