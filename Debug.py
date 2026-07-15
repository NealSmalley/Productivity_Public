import sqlite3

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from Tables.Cur_Date_Table import delete_cur_date
from Tables.Last_Week_Date_Table import delete_last_week
from Tables.Shared_Table_Functions import get_date, insert_one


def print_list(list):
    for item in list:
        print(item)

def table_matching():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        SELECT t.name, ct.name
        FROM tasks t
        LEFT JOIN completed_tasks ct
        ON ct.name = t.name
    """)

    for row in cur.fetchall():
        print(row)


def reset_yesterday_date():
    yesterday_date = datetime.now(ZoneInfo("America/Denver")) - timedelta(days=1)
    print("yesterday_date: "+str(yesterday_date))
    script_get = "SELECT date FROM cur_date LIMIT 1"
    cur_date1 = get_date(script_get)
    print("get cur date1: " + str(cur_date1))
    delete_cur_date()
    script_insert = """
        INSERT OR IGNORE INTO cur_date (
            date
        )
        VALUES (?)
        """
    insert_one(yesterday_date, script_insert)
    cur_date2 = get_date(script_get)
    print("get cur date2: " + str(cur_date2))

def reset_last_week_date():
    last_week_date = datetime.now(ZoneInfo("America/Denver")) - timedelta(days=7)
    delete_last_week()
    script_insert = """
        INSERT OR IGNORE INTO last_week (
            date
        )
        VALUES (?)
        """
    insert_one(last_week_date, script_insert)


if __name__ == '__main__':
    table_matching()