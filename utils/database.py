import sqlite3
import json
import os

DB_PATH = "recap_cache.db"

def init_db():
    """Initialize the SQLite database for caching results."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS analysis_cache (
            source_url TEXT PRIMARY KEY,
            title TEXT,
            transcript TEXT,
            summary TEXT,
            action_items TEXT,
            key_decisions TEXT,
            open_questions TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def get_cached_result(source_url):
    """Retrieve a cached analysis result if it exists."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM analysis_cache WHERE source_url = ?", (source_url,))
    row = c.fetchone()
    conn.close()
    
    if row:
        return {
            "source": row[0],
            "title": row[1],
            "transcript": row[2],
            "summary": row[3],
            "action_items": row[4],
            "key_decisions": row[5],
            "open_questions": row[6]
        }
    return None

def save_to_cache(source_url, result):
    """Save an analysis result to the cache."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        INSERT OR REPLACE INTO analysis_cache 
        (source_url, title, transcript, summary, action_items, key_decisions, open_questions)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        source_url,
        result["title"],
        result["transcript"],
        result["summary"],
        result["action_items"],
        result["key_decisions"],
        result["open_questions"]
    ))
    conn.commit()
    conn.close()

def get_all_history():
    """Retrieve all cached analyses for the sidebar history."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT source_url, title, timestamp FROM analysis_cache ORDER BY timestamp DESC")
    rows = c.fetchall()
    conn.close()
    
    return [{"source": r[0], "title": r[1], "timestamp": r[2]} for r in rows]
