from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from To_do_list.db.Tables.Backend import insert_task_into_tasks
from To_do_list.db.Tables.Completed_Table import get_daily_completed_task_dates, delete_daily_from_completed_tasks, \
    get_weekly_completed_task_dates, delete_weekly_from_completed_tasks
from To_do_list.db.Tables.Shared_Table_Functions import create_table, get_task, get_conn, insert_two
from To_do_list.db.Tables.Task_Table import get_daily_not_completed_task_dates, delete_daily_from_tasks, \
    get_weekly_not_completed_task_dates, delete_weekly_from_tasks
from To_do_list.db.turso_http import execute
from To_do_list.db.turso_http import fetch_one
from To_do_list.db.turso_http import fetch_all

def create_ordinal_ocurrence_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS ordinal_occurrences (
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """
    )

def edit_daily_task_name(task_name, new_task_name):
    execute(
        """
        UPDATE daily_tasks
        SET name = ?
        WHERE name = ?
        """,
        (new_task_name, task_name),
    )

def change_to_today(date_str):
    dt = datetime.fromisoformat(date_str)
    today = datetime.now(ZoneInfo("America/Denver"))
    dt = dt.replace(
        year=today.year,
        month=today.month,
        day=today.day
    )
    return dt

def restart_daily_tasks():
    daily_not_completed_tasks_and_dates = get_daily_not_completed_task_dates()
    delete_daily_from_tasks()
    daily_completed_tasks_and_dates = get_daily_completed_task_dates()
    all_daily_and_dates = daily_not_completed_tasks_and_dates + daily_completed_tasks_and_dates
    for daily_task in all_daily_and_dates:
        task_name = daily_task["name"]
        task_date = daily_task["due"]
        today_date = change_to_today(str(task_date))
        task = [task_name, today_date]
        insert_task_into_tasks(task)
    delete_daily_from_completed_tasks()

def insert_ordinal_occurrence_task(name, due):
    script = """
            INSERT OR IGNORE INTO ordinal_occurrences (
                name, due
            )
            VALUES (?, ?)
            """
    insert_two(name, due, script)

def delete_ordinal_occurrence_task(name):
    script = """
        SELECT *
        FROM ordinal_occurrences
        WHERE name = ?
    """

    if get_task(name, script):
        try:
            execute(
                "DELETE FROM ordinal_occurrences WHERE name = ?",
                (name,),
            )
        except Exception:
            print("Error: didn't delete ordinal_occurrences:", name)

def drop_ordinal_occurrences_table():
    execute("DROP TABLE IF EXISTS ordinal_occurrences")

def get_ordinal_occurrence(name):
    result = fetch_one(
        """
        SELECT *
        FROM ordinal_occurrences
        WHERE name = ?
        """,
        (name,),
    )

    if result is None:
        print("not found in ordinal_occurrences:", name)

    return result


def get_all_ordinal_occurrences():
    rows = fetch_all("SELECT name, due FROM ordinal_occurrences")
    return rows

def ordinal_occurrence(year, month, day, num):
    #first_sunday
    #first, second, third... of the month
    of_the_month = {
        "first" : "1",
        "second" : "2",
        "third" : "3",
        "fourth" : "4",
        "fifth" : "5",
        "sixth" : "6"
    }

    days_of_the_week = {
        "monday" : "0",
        "tuesday" : "1",
        "wednesday" : "2",
        "thursday" : "3",
        "friday" : "4",
        "saturday" : "5",
        "sunday" : "6"
    }
    occurrence_num = int(of_the_month[num])
    target_weekday = int(days_of_the_week[day])
    dt = datetime(year, month, 1, tzinfo=ZoneInfo("America/Denver"))
    days_until_target = (target_weekday - dt.weekday()) % 7
    dt += timedelta(days=days_until_target)
    dt += timedelta(weeks=occurrence_num - 1)
    if dt.month != month:
        raise ValueError(f"There is no {num} {day} in this month.")
    return dt