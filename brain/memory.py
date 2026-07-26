# brain/memory.py

import sqlite3

from config import (
    DATABASE_PATH,
    MEMORY_LIMIT
)


def init_db():

    conn = sqlite3.connect(
        DATABASE_PATH
    )

    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS memory(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_text TEXT,
        assistant_text TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_memory(
    user_text,
    assistant_text
):

    conn = sqlite3.connect(
        DATABASE_PATH
    )

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO memory(
            user_text,
            assistant_text
        )
        VALUES (?,?)
        """,
        (
            user_text,
            assistant_text
        )
    )

    conn.commit()
    conn.close()


def get_memory():

    conn = sqlite3.connect(
        DATABASE_PATH
    )

    cur = conn.cursor()

    cur.execute(
        """
        SELECT
        user_text,
        assistant_text
        FROM memory
        ORDER BY id DESC
        LIMIT ?
        """,
        (
            MEMORY_LIMIT,
        )
    )

    rows = cur.fetchall()

    conn.close()

    rows.reverse()

    return rows