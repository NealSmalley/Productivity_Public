from ...db.turso_http import execute
from ...db.turso_http import fetch_one


def create_last_scripture_table():
    execute("""
        CREATE TABLE IF NOT EXISTS last_scripture_table (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            last_scripture TEXT
        )
    """)

def get_last_scripture():
    result = fetch_one("""
        SELECT last_scripture
        FROM last_scripture_table
        WHERE id = 1
    """)

    if result is None:
        raise Exception(f"result not found in last_scripture_table: {result}")

    return result["last_scripture"]

def set_last_scripture(scripture):
    execute("""
        INSERT INTO last_scripture_table (id, last_scripture)
        VALUES (1, ?)
        ON CONFLICT(id) DO UPDATE SET
            last_scripture = excluded.last_scripture
    """, (scripture,))

def drop_last_scripture_table():
    execute("DROP TABLE IF EXISTS last_scripture_table")
