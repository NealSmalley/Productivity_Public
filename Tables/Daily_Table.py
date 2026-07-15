import sqlite3
from datetime import datetime
from zoneinfo import ZoneInfo

from Tables.Backend import insert_task_into_tasks
from Tables.Complete_Table import get_daily_completed_task_dates, delete_daily_from_completed_tasks, \
    get_weekly_completed_task_dates, delete_weekly_from_completed_tasks
from Tables.Shared_Table_Functions import get_task
from Tables.Task_Table import get_daily_not_completed_task_dates, delete_daily_from_tasks, \
    get_weekly_not_completed_task_dates, delete_weekly_from_tasks


def edit_daily_task_name(task_name, new_task_name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        UPDATE daily_tasks
        SET name = ?
        WHERE name = ?
    """, (new_task_name, task_name))
    conn.commit()
    conn.close()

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
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute(
            """
            INSERT INTO daily_tasks (
                name
            )
            VALUES (?)
            """, (name,))
        conn.commit()
        return "success"
    except sqlite3.IntegrityError:
        print(f"Error: {name} already exists in daily table")
        return "duplicate"

def delete_daily_task(name):
    conn = sqlite3.connect("tasks.db")
    script = """
            SELECT *
            FROM daily_tasks
            WHERE name = ?
            """
    if get_task(name, script):
    #if get_daily_task(name):
        try:
            cur = conn.cursor()
            cur.execute(
                "DELETE FROM daily_tasks WHERE name = ?", (name,)
            )
        except:
            print("Error: didn't delete daily task: ", name)
        finally:
            conn.commit()
            conn.close()

def delete_daily_task_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS daily_tasks")
    conn.commit()
    conn.close()

def get_daily_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute(
            """
            SELECT *
            FROM daily_tasks
            WHERE name = ?
            """,
            (name,)
        )
        result = cur.fetchone()
        print("success task found in daily table: ", result)
        return result
    except:
        print("not found in daily table: ", name)
    finally:
        conn.close()

def get_all_daily_tasks():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("SELECT name FROM daily_tasks")
    tasks = [row[0] for row in cur.fetchall()]
    conn.close()
    return tasks
