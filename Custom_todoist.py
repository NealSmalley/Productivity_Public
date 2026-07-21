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
from Tables.Location_Table import get_missing_location_tasks, drop_location_table
from Tables.Monthly_Table import restart_monthly_tasks
from Tables.Once_Table import drop_once_table
from Tables.School_Table import drop_school_table
from Tables.Shared_Table_Functions import create_table, get_date, insert_one
from Tables.Task_Table import show_task_table, drop_task_table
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
    print("Daily Restart")
    create_cur_date_table()
    if new_day_checker():

        restart_daily_tasks()
        now = get_now()
        replace_cur_date(now)


def new_day_checker():
    now = get_now()
    now_day = now.day
    show_cur_date()
    cur_date = get_date("SELECT date FROM cur_date LIMIT 1")
    #replace_cur_date(now)
    if cur_date is None:
        insert_cur_date(now)
        return False
    else:
        dt_obj = datetime.fromisoformat(cur_date)
        last_day = dt_obj.day
        if last_day != now_day:
            return True
        else:
            return False


def weekly_restart():
    print("Weekly Restart")
    create_last_week_table()
    now = get_now()
    today = now.date()
    script = "SELECT date FROM last_week LIMIT 1"
    last_week = get_date(script)
    if last_week is None:
        insert_last_week(now)
    else:
        last_week_dt = datetime.fromisoformat(last_week)
        last_week_date = last_week_dt.date()
        if today >= last_week_date + timedelta(days=7):

            restart_weekly_tasks()
            delete_last_week()
            insert_last_week(now)

def monthly_restart():
    print("Monthly Restart")
    last_month_table()
    now = get_now()
    now_month = now.month
    script = "SELECT date FROM last_month LIMIT 1"
    last_month_date = get_date(script)
    if last_month_date is None:
        insert_last_month(now)
    else:
        dt_obj = datetime.fromisoformat(last_month_date)
        last_month = dt_obj.month

        if last_month != now_month:

            restart_monthly_tasks()
            delete_last_month()
            insert_last_month(now)

def create_tables():
    print("Create Tables")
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
        """,
        """
            CREATE TABLE IF NOT EXISTS cur_date (
                date TEXT
            )
        """

    ]
    for table in tables_list:
        create_table(table)

# """
#             CREATE TABLE IF NOT EXISTS tasks_backup AS
#             SELECT * FROM tasks
#         """,

def get_missing_task_information():
    rows = fetch_all("""
        SELECT
            t.name,
            CASE
                WHEN tl.name IS NULL AND e.name IS NULL
                THEN 1
                ELSE 0
            END AS missing_location,
            CASE
                WHEN it.name IS NULL
                 AND e.name IS NULL
                 AND m.micro_task_name IS NULL
                THEN 1
                ELSE 0
            END AS missing_importance
        FROM tasks t
        LEFT JOIN task_locations tl
            ON t.name = tl.name
        LEFT JOIN importance_tasks it
            ON t.name = it.name
        LEFT JOIN events e
            ON t.name = e.name
        LEFT JOIN micro_tasks m
            ON t.name = m.micro_task_name
        WHERE
            (tl.name IS NULL AND e.name IS NULL)
            OR
            (
                it.name IS NULL
                AND e.name IS NULL
                AND m.micro_task_name IS NULL
            )
    """)

    missing_locations = []
    missing_importance = []

    for row in rows:
        if row["missing_location"] == 1:
            missing_locations.append(row["name"])

        if row["missing_importance"] == 1:
            missing_importance.append(row["name"])

    return missing_locations, missing_importance

def display_refresh(all_priority_lists_sorted):
    display_list = display(all_priority_lists_sorted)
    input_instructions()
    missing_locations, missing_importance = get_missing_task_information()
    if missing_locations:
        print("Add locations to the following tasks:")
        for missing_location in missing_locations:
            print(f"\t {missing_location}")
    if missing_importance:
        print("Add importance to the following tasks:")
        for missing in missing_importance:
            print(f"\t {missing}")
    print("input_commands")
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
    # drop_task_table()
    # drop_once_table()
    # drop_school_table()
    # drop_location_table()
    create_tables()
    #all_tasks = school_task_parsers()
    refresh_list()
    # not_completed_task_list = not_completed_tasks()
    # priority_list = tasks_with_priorities(not_completed_task_list)
    # all_priority_lists_sorted = priority_by_date_sort(priority_list)
    # display_refresh(all_priority_lists_sorted)
    #clear_screen()
    #main()

if __name__ == "__main__":
    main()
