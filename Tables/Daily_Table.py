from datetime import datetime
from zoneinfo import ZoneInfo

from Tables.Backend import insert_task_into_tasks
from Tables.Completed_Table import get_daily_completed_task_dates, delete_daily_from_completed_tasks, \
    get_weekly_completed_task_dates, delete_weekly_from_completed_tasks
from Tables.Shared_Table_Functions import get_task, get_conn
from Tables.Task_Table import get_daily_not_completed_task_dates, delete_daily_from_tasks, \
    get_weekly_not_completed_task_dates, delete_weekly_from_tasks
from turso_http import execute
from turso_http import fetch_one
from turso_http import fetch_all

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
        task_name = daily_task[0]
        task_date = daily_task[1]
        today_date = change_to_today(str(task_date))
        task = [task_name, today_date]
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

def delete_daily_task_table():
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
