from datetime import datetime
from zoneinfo import ZoneInfo

from To_do_list.utils.Datetime_helper import get_now
from To_do_list.db.Tables.Backend import insert_task_into_tasks
from To_do_list.db.Tables.Completed_Table import get_daily_completed_task_dates, delete_daily_from_completed_tasks, \
    get_weekly_completed_task_dates, delete_weekly_from_completed_tasks
from To_do_list.db.Tables.Shared_Table_Functions import create_table, get_task, get_conn
from To_do_list.db.Tables.Task_Table import get_daily_not_completed_task_dates, delete_daily_from_tasks, \
    get_weekly_not_completed_task_dates, delete_weekly_from_tasks, delete_task_from_task_table
from To_do_list.db.turso_http import execute
from To_do_list.db.turso_http import fetch_one
from To_do_list.db.turso_http import fetch_all

def create_daily_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS daily_tasks (
                name TEXT,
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

def restart_all_past_daily_tasks():
    #You don't want to restart all daily tasks because some daily tasks are scheduled for the future not today
    daily_completed_tasks_and_dates = get_daily_completed_task_dates()
    daily_late_tasks_and_dates = get_daily_late_dates()
    all_daily_and_dates = daily_completed_tasks_and_dates + daily_late_tasks_and_dates

    for daily_task in all_daily_and_dates:
        task_name = daily_task["name"]
        print("DAILY RESTART DELETING:", task_name)
        task_date = daily_task["due"]
        today_date = change_to_today(str(task_date))
        task = [task_name, today_date]
        delete_task_from_task_table(task_name)
        insert_task_into_tasks(task)
    delete_daily_from_completed_tasks()

def insert_daily_task(name):
    try:
        execute(
            """
            INSERT INTO daily_tasks (
                name
            )
            VALUES (?)
            """,
            (name,),
        )
        return "success"

    except RuntimeError as error:
        if "UNIQUE constraint failed" in str(error):
            print(f"Error: {name} already exists in daily table")
            return "duplicate"
        else:
            raise

def delete_daily_task(name):
    script = """
        SELECT *
        FROM daily_tasks
        WHERE name = ?
    """

    if get_task(name, script):
        try:
            execute(
                "DELETE FROM daily_tasks WHERE name = ?",
                (name,),
            )
        except Exception:
            print("Error: didn't delete daily task:", name)

def drop_daily_task_table():
    execute("DROP TABLE IF EXISTS daily_tasks")

def get_daily_task(name):
    result = fetch_one(
        """
        SELECT *
        FROM daily_tasks
        WHERE name = ?
        """,
        (name,),
    )

    if result is not None:
        print("success task found in daily table:", result)
    else:
        print("not found in daily table:", name)

    return result

def get_all_daily_tasks():
    rows = fetch_all("SELECT name FROM daily_tasks")
    return [row["name"] for row in rows]

def get_daily_late_dates():
    try:
        now = get_now()

        return fetch_all("""
            SELECT tasks.name, tasks.due
            FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM daily_tasks
                WHERE tasks.name = daily_tasks.name
            )
            AND tasks.due < ?
        """, (now,))

    except Exception as error:
        print("Error getting daily task dates:", error)
        return []
