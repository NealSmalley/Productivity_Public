
from To_do_list.utils.Datetime_helper import is_str_datetime
from To_do_list.db.Tables.Shared_Table_Functions import insert_one, get_conn
from datetime import datetime
from To_do_list.db.turso_http import execute
from To_do_list.db.turso_http import fetch_one

def create_last_week_table():
    execute("""
        CREATE TABLE IF NOT EXISTS last_week (
            date TEXT
        )
    """)

def get_last_week():
    row = fetch_one("SELECT date FROM last_week LIMIT 1")

    if row:
        return row["date"]

    return None

def get_last_week_day_saved():
    last_week = get_last_week()
    if isinstance(last_week, str):
        last_week = datetime.fromisoformat(last_week)
    return last_week.day




def insert_last_week(now):
    script = """
            INSERT OR IGNORE INTO last_week (
                date
            )
            VALUES (?)
            """
    insert_one(now, script)

def delete_last_week():
    execute("DELETE FROM last_week")