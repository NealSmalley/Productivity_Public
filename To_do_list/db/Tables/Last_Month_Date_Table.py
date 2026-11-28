
from To_do_list.db.Tables.Shared_Table_Functions import insert_one, get_conn
from To_do_list.db.turso_http import execute
from To_do_list.db.turso_http import fetch_one

def last_month_table():
    execute("""
        CREATE TABLE IF NOT EXISTS last_month (
            date TEXT
        )
    """)

def get_last_month():
    row = fetch_one("SELECT date FROM last_month LIMIT 1")

    if row:
        return row["date"]

    return None

def delete_last_month():
    execute("DELETE FROM last_month")

def insert_last_month(now):
    script = """
            INSERT OR IGNORE INTO last_month (
                date
            )
            VALUES (?)
            """
    insert_one(now, script)