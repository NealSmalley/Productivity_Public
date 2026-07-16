import sqlite3

def no_repeating_days_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS no_repeating_days_table(
            name TEXT,
            day TEXT,
            UNIQUE(name)
        )
    """)