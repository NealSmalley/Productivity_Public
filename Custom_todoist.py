from Cmds.Input_cmds import input_instructions, input_commands
from Datetime_helper import get_now
from Parser import school_task_parsers
from Priority import tasks_with_priorities, priority_by_date_sort
from Display import display
from Ignore import not_completed_tasks
from Tables.Backend import *
from datetime import datetime
from zoneinfo import ZoneInfo

from Tables.Daily_Table import restart_daily_tasks
from Tables.Event_Table import drop_events_table
from Tables.Importance_Table import get_missing_importance_tasks
from Tables.Last_Month_Date_Table import last_month_table, delete_last_month, insert_last_month
from Tables.Last_Week_Date_Table import insert_last_week, create_last_week_table, delete_last_week
from Tables.Location_Table import get_missing_location_tasks
from Tables.Monthly_Table import restart_monthly_tasks
from Tables.Shared_Table_Functions import create_table, get_date, insert_one
from Tables.Weekly_Table import restart_weekly_tasks


#completed
#("sometime today", ["Add prioritize to private github", "", now, 0, 0, ""]),

def create_cur_date_table():
    cur_date_table = """
                CREATE TABLE IF NOT EXISTS cur_date (
                    date TEXT
                )
            """
    create_table(cur_date_table)

def daily_restart():
    create_cur_date_table()
    if new_day_checker():
        print("Daily Restart")
        restart_daily_tasks()
        now = get_now()
        replace_cur_date(now)
def replace_cur_date(new_date):
    delete_cur_date()
    insert_cur_date(new_date)
def new_day_checker():
    cur_date = get_date("SELECT date FROM cur_date LIMIT 1")
    dt_obj = datetime.fromisoformat(cur_date)
    last_day = dt_obj.day
    now = get_now()
    now_day = now.day
    if last_day != now_day:
        return True
    else:
        return False
def insert_cur_date(now):
    script = """
            INSERT OR IGNORE INTO cur_date (
                date
            )
            VALUES (?)
            """
    insert_one(now, script)
def weekly_restart():
    create_last_week_table()

    script = "SELECT date FROM last_week LIMIT 1"
    last_week = get_date(script)

    last_week_dt = datetime.fromisoformat(last_week)
    now = get_now()

    last_week_date = last_week_dt.date()
    today = now.date()

    if today >= last_week_date + timedelta(days=7):
        print("Weekly Restart")
        restart_weekly_tasks()
        delete_last_week()
        insert_last_week(now)

def monthly_restart():
    last_month_table()
    script = "SELECT date FROM last_month LIMIT 1"
    last_month_date = get_date(script)
    dt_obj = datetime.fromisoformat(last_month_date)
    last_month = dt_obj.month
    now = get_now()
    now_month = now.month
    if last_month != now_month:
        print("Monthly Restart")
        restart_monthly_tasks()
        delete_last_month()
        insert_last_month(now)

def create_tables():
    tables_list = [
        """
            CREATE TABLE IF NOT EXISTS websites (
                name TEXT,
                website TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS canvas_files (
                name TEXT,
                grade_file TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS learningsuite_files(
                name TEXT,
                what_if_file TEXT,
                assignments_file TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS tasks (
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS once_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS repeating_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS daily_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS weekly_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS monthly_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS yearly_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS micro_tasks (
                micro_task_name TEXT,
                main_task_name TEXT,
                micro_task_date TEXT,
                micro_task_yr TEXT,
                UNIQUE(micro_task_name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS completed_tasks (
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS school_tasks (
                name TEXT,
                due TEXT,
                assignment_type TEXT,
                score TEXT,
                class_type TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS task_locations (
                name TEXT,
                location TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS events (
                name TEXT,
                date TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS notes (
                name TEXT,
                note TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS importance_tasks (
                name TEXT,
                importance TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS food_tasks (
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """
    ]
    for table in tables_list:
        create_table(table)

# """
#             CREATE TABLE IF NOT EXISTS tasks_backup AS
#             SELECT * FROM tasks
#         """,


def display_refresh(all_priority_lists_sorted):
    display_list = display(all_priority_lists_sorted)
    input_instructions()
    missing_location_tasks = get_missing_location_tasks()
    if missing_location_tasks:
        print("Add locations to the following tasks:")
        for missing_location in missing_location_tasks:
            print(f"\t {missing_location}")
    missing_importance_tasks = get_missing_importance_tasks()
    if missing_importance_tasks:
        print("Add importance to the following tasks:")
        for missing_importance in missing_importance_tasks:
            print(f"\t {missing_importance}")
    input_commands(display_list)

def refresh_list():
    not_completed_task_list = not_completed_tasks()
    priority_list = tasks_with_priorities(not_completed_task_list)
    all_priority_lists_sorted = priority_by_date_sort(priority_list)
    #priority_by_importance()
    display_refresh(all_priority_lists_sorted)
    refresh_list()

def main():
    daily_restart()
    weekly_restart()
    monthly_restart()
    create_tables()
    all_tasks = school_task_parsers()
    refresh_list()
    # not_completed_task_list = not_completed_tasks()
    # priority_list = tasks_with_priorities(not_completed_task_list)
    # all_priority_lists_sorted = priority_by_date_sort(priority_list)
    # display_refresh(all_priority_lists_sorted)
    #clear_screen()
    #main()

if __name__ == "__main__":
    main()
