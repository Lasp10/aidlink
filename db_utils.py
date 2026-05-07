import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), 'data', 'aidlink.db')

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Impact stats table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS impact_stats (
        key TEXT PRIMARY KEY,
        value INTEGER DEFAULT 0
    )
    ''')

    # Initialize keys if they don't exist
    stats = [('total_searches', 0), ('total_users', 0), ('total_helped', 0)]
    for key, val in stats:
        cursor.execute('INSERT OR IGNORE INTO impact_stats (key, value) VALUES (?, ?)', (key, val))

    conn.commit()
    conn.close()

def increment_stat(key):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('UPDATE impact_stats SET value = value + 1 WHERE key = ?', (key,))
    conn.commit()
    conn.close()

def get_stats():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT key, value FROM impact_stats')
    rows = cursor.fetchall()
    conn.close()
    return {row[0]: row[1] for row in rows}

if __name__ == '__main__':
    init_db()
    print("Database initialized.")
    print("Current stats:", get_stats())
