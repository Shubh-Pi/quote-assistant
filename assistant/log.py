import sqlite3

from assistant.config import DB_PATH

def init_log(db_path=DB_PATH):
    db = sqlite3.connect(db_path)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS request_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            message TEXT, 
            route   TEXT,
            reply TEXT,
            response_ms INTEGER,
            created_at  TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.commit()
    db.close()
    
def log_request(message, route, reply, response_ms, db_path=DB_PATH):
    db = sqlite3.connect(db_path)
    try:
        db.execute(
            "INSERT INTO request_log (message, route, reply, response_ms) VALUES (?, ?, ?, ?)",
            (message, route, reply, response_ms),
        )
        db.commit()
    finally:
        db.close()
        