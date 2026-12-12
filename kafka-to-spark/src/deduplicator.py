import sqlite3

from config import STATE_DB_PATH


class Deduplicator:
    def __init__(self, db_path=STATE_DB_PATH):
        self.connection = sqlite3.connect(db_path)
        self.connection.execute(
            "CREATE TABLE IF NOT EXISTS seen (rcid INTEGER PRIMARY KEY)"
        )
        self.connection.commit()

    def is_new(self, rcid):
        query = "SELECT 1 FROM seen WHERE rcid = ?"
        return self.connection.execute(query, (rcid,)).fetchone() is None

    def mark_seen(self, rcid):
        self.connection.execute("INSERT OR IGNORE INTO seen (rcid) VALUES (?)", (rcid,))
        self.connection.commit()

    def close(self):
        self.connection.close()