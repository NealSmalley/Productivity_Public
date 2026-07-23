from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from turso_http import fetch_all

from Datetime_helper import get_now
from Tables.Shared_Table_Functions import insert_two
from Tables.Completed_Table import *
from Tables.Cur_Date_Table import *






def add_daily_to_completed(all_daily_tasks):
    now = get_now()
    for name in all_daily_tasks:
        task = [name, now]
        insert_completed_task(task)



def insert_task_into_tasks(task):
    name = task[0]
    due = task[1]
    script = """
                INSERT OR IGNORE INTO tasks (
                    name, due
                )
                VALUES (?, ?)
            """
    insert_two(name, due, script)






def get_non_matching_tasks():
    rows = fetch_all("""
            SELECT t.*
            FROM tasks t
            WHERE NOT EXISTS (
                SELECT 1
                FROM completed_tasks ct
                WHERE LOWER(TRIM(ct.name)) = LOWER(TRIM(t.name))
            )
        """)
    return rows




if __name__ == '__main__':
    # last_week_table()
    now = get_now()
    # last_week = now - timedelta(days=7)
    # delete_last_week()
    # insert_last_week(last_week)
    #show_last_week_table()
    # delete_cur_date()
    # insert_cur_date(yesterday)
    # show_cur_date_table()
    # insert_cur_date(now)
    # show_daily_task_table()
    #delete_task_from_task_table('bad_month_test6')
    #show_task_table()
    #show_school_table()
    # print("\n")
    #show_completed_task_table()
    #delete_completed_table()
    #show_completed_task_table()
    # show_cur_date_table()
    # restart_daily_tasks()
    #delete_task_table()
    #show_school_table()
    #show_task_table()
    #show_micro_task_table()
    #delete_task_from_micro_task_table("micro task1")
    #show_micro_task_table()
    #show_daily_task_table()
    #show_weekly_task_table()
    #show_monthly_task_table()
    #show_repeating_task_table()