import sqlite3
import os

DB_PATH = os.getenv('DB_PATH', 'portfolio.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS visitors (
            id INTEGER PRIMARY KEY,
            count INTEGER DEFAULT 0
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # Initialize visitor count if not exists
    if not conn.execute('SELECT * FROM visitors WHERE id = 1').fetchone():
        conn.execute('INSERT INTO visitors (id, count) VALUES (1, 0)')
    conn.commit()
    conn.close()

def increment_visitor():
    conn = get_db()
    conn.execute('UPDATE visitors SET count = count + 1 WHERE id = 1')
    count = conn.execute('SELECT count FROM visitors WHERE id = 1').fetchone()[0]
    conn.commit()
    conn.close()
    return count

def save_message(name, email, message):
    conn = get_db()
    conn.execute('INSERT INTO messages (name, email, message) VALUES (?, ?, ?)', (name, email, message))
    conn.commit()
    conn.close()

def get_messages():
    conn = get_db()
    msgs = conn.execute('SELECT * FROM messages ORDER BY timestamp DESC').fetchall()
    conn.close()
    return [dict(msg) for msg in msgs]

def get_visitor_count():
    conn = get_db()
    count = conn.execute('SELECT count FROM visitors WHERE id = 1').fetchone()[0]
    conn.close()
    return count