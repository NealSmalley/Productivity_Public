import sqlite3
from datetime import datetime
from zoneinfo import ZoneInfo
from Tables.Complete_Table import get_monthly_completed_task_dates, delete_monthly_from_completed_tasks
from Tables.Shared_Table_Functions import insert_two

def edit_monthly_task_name(task_name, new_task_name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        UPDATE monthly_tasks
        SET name = ?
        WHERE name = ?
    """, (new_task_name, task_name))
    conn.commit()
    conn.close()

def restart_monthly_tasks():
    all_monthly_tasks = get_all_monthly_tasks()
    monthly_tasks_and_dates = get_monthly_completed_task_dates()
    for monthly_task in all_monthly_tasks:
        for monthly_task_and_date in monthly_tasks_and_dates:
            if monthly_task_and_date[0] == monthly_task:
                task_date = monthly_task_and_date[1]
                today_date = last_month_to_today(task_date)
                task = [monthly_task, today_date]
                script = """
            INSERT INTO tasks (
                name, due
            )
            VALUES (?, ?)
            """
                insert_two(task, script)
                #insert_task_table(task)
    delete_monthly_from_completed_tasks()

def get_all_monthly_tasks():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("SELECT name FROM monthly_tasks")
    tasks = [row[0] for row in cur.fetchall()]
    conn.close()
    return tasks

# def insert_monthly_task(conn, name):
#     cur = conn.cursor()
#     try:
#         cur.execute(
#             """
#             INSERT INTO monthly_tasks (
#                 name
#             )
#             VALUES (?)
#             """, (name,))
#         conn.commit()
#         return "success"
#     except sqlite3.IntegrityError:
#         print(f"Error: {name} already exists in monthly table")
#         return "duplicate"

def delete_monthly_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM monthly_tasks WHERE name = ?", (name,)
    )
    conn.commit()
    conn.close()


def delete_monthly_task_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS monthly_tasks")
    conn.commit()
    conn.close()

def last_month_to_today(date_str):
    dt = datetime.fromisoformat(date_str)
    today = datetime.now(ZoneInfo("America/Denver"))
    dt = dt.replace(
        year=today.year,
        month=today.month,
        day=today.day
    )
    return dt

def get_monthly_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute(
            """
            SELECT *
            FROM monthly_tasks
            WHERE name = ?
            """,
            (name,)
        )
        result = cur.fetchone()
        print("success task found in monthly table: ", result)
        return result
    except:
        print("not found in monthly table: ", name)
    finally:
        conn.close()