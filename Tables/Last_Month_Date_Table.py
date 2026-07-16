import sqlite3

from Tables.Shared_Table_Functions import insert_one


def last_month_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
            CREATE TABLE IF NOT EXISTS last_month (
                date TEXT
            )
        """)

def get_last_month():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("SELECT date FROM last_month LIMIT 1")
    row = cur.fetchone()
    conn.close()

    if row:
        return row[0]  # the date string
    return None

def delete_last_month():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM last_month"
    )
    conn.commit()
    conn.close()

def insert_last_month(now):
    script = """
            INSERT OR IGNORE INTO last_month (
                date
            )
            VALUES (?)
            """
    insert_one(now, script)