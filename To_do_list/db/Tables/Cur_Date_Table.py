from datetime import datetime

from ...db.Tables.Shared_Table_Functions import get_conn, show_table
from ...db.turso_http import execute


def create_cur_date_table():
    execute("""
        CREATE TABLE IF NOT EXISTS cur_date (
            date TEXT
        )
    """)

def get_cur_year():
    return datetime.now().year

def update_cur_date(date):
    execute(
        """
        UPDATE cur_date
        SET date = ?
        """,
        (date,),
    )

def insert_cur_date(date):
    execute(
        """
        INSERT OR IGNORE INTO cur_date (
            date
        )
        VALUES (?)
        """,
        (date,),
    )

def delete_cur_date():
    execute("DELETE FROM cur_date")

def replace_cur_date(new_date):
    delete_cur_date()
    insert_cur_date(new_date)

def show_cur_date():
    show_table("cur_date")
