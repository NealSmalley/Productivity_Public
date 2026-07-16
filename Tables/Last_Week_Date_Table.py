import sqlite3

from Datetime_helper import is_str_datetime
from Tables.Shared_Table_Functions import insert_one
from datetime import datetime


def create_last_week_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
            CREATE TABLE IF NOT EXISTS last_week (
                date TEXT
            )
        """)

def get_last_week():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("SELECT date FROM last_week LIMIT 1")
    row = cur.fetchone()
    conn.close()

    if row:
        return row[0]  # the date string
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
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM last_week"
    )
    conn.commit()
    conn.close()