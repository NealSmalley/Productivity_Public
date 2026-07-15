import sqlite3
from datetime import datetime


def cur_date_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
            CREATE TABLE IF NOT EXISTS cur_date (
                date TEXT
            )
        """)

def get_cur_year():
    return datetime.now().year

# def insert_cur_date(date):
#     conn = sqlite3.connect("tasks.db")
#     cur = conn.cursor()
#     cur.execute(
#         """
#         INSERT OR IGNORE INTO cur_date (
#             date
#         )
#         VALUES (?)
#         """, (date,))
#     conn.commit()

def delete_cur_date():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM cur_date"
    )
    conn.commit()
    conn.close()
