import sqlite3
import os
from datetime import datetime
from pathlib import Path

# Robust path resolution to ensure DB is always in AIDLINK/data/
BASE_DIR = Path(__file__).resolve().parent
if BASE_DIR.name != 'AIDLINK':
    DB_PATH = os.path.join(BASE_DIR, 'AIDLINK', 'data', 'aidlink.db')
else:
    DB_PATH = os.path.join(BASE_DIR, 'data', 'aidlink.db')

def init_db():
    try:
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
        return True
    except Exception as e:
        print(f"Warning: Could not initialize database at {DB_PATH}: {e}")
        return False

def increment_stat(key):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('UPDATE impact_stats SET value = value + 1 WHERE key = ?', (key,))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Warning: Could not update stat {key}: {e}")

def get_stats():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT key, value FROM impact_stats')
        rows = cursor.fetchall()
        conn.close()
        return {row[0]: row[1] for row in rows}
    except Exception as e:
        print(f"Warning: Could not fetch stats: {e}")
        return {'total_searches': 0, 'total_users': 0, 'total_helped': 0}

if __name__ == '__main__':
    if init_db():
        print(f"Database initialized at {DB_PATH}")
        print("Current stats:", get_stats())
    else:
        print("Database initialization failed.")
