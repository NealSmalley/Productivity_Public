from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from Datetime_helper import get_now, get_last_week
from Tables.Backend import insert_task_into_tasks
from Tables.Completed_Table import get_weekly_completed_task_dates, delete_weekly_from_completed_tasks, \
    delete_completed_task
from Tables.Daily_Table import change_to_today
from Tables.Shared_Table_Functions import insert_two, get_conn
from Tables.Task_Table import get_weekly_not_completed_task_dates, delete_weekly_from_tasks, delete_task_from_task_table
from turso_http import execute
from turso_http import fetch_all
from turso_http import fetch_one

def create_weekly_table():
    execute("""
        CREATE TABLE IF NOT EXISTS weekly_tasks (
            name TEXT,
            UNIQUE(name)
        )
    """)

def restart_all_past_weekly_tasks():
    weekly_completed_tasks_and_dates = get_weekly_completed_task_dates()
    print(f"Weekly Completed Tasks: {weekly_completed_tasks_and_dates}")
    weekly_late_tasks_and_dates = get_weekly_late_dates()
    print(f"Weekly Late Tasks: {weekly_late_tasks_and_dates}")
    all_weekly_and_dates = weekly_completed_tasks_and_dates + weekly_late_tasks_and_dates
    print(f"All weekly tasks: {all_weekly_and_dates}")
    for weekly_task in all_weekly_and_dates:
        print("all_weekly_and_dates is running")
        task_name = weekly_task["name"]
        task_date = weekly_task["due"]
        print(f"task_name: {task_name}")
        if is_multiple_of_week(str(task_date)):
            print("is_multiple_of_week is running")
            today_date = change_to_today(str(task_date))
            print(f"Task: {task_name}, Date: {today_date}")
            task = [task_name, today_date]
            delete_task_from_task_table(task_name)
            insert_task_into_tasks(task)
            delete_completed_task(task_name)


def is_multiple_of_week(date_str):
    dt = datetime.fromisoformat(date_str)
    today = datetime.now(ZoneInfo("America/Denver"))

    time_passed = today - dt
    print(f"time_passed: {time_passed}")

    if time_passed < timedelta(days=7):
        return False
    return True



def edit_weekly_task_name(task_name, new_task_name):
    execute(
        """
        UPDATE weekly_tasks
        SET name = ?
        WHERE name = ?
        """,
        (new_task_name, task_name),
    )

def last_week_to_today(date_str):
    dt = datetime.fromisoformat(date_str)
    today = datetime.now(ZoneInfo("America/Denver"))
    dt = dt.replace(
        year=today.year,
        month=today.month,
        day=today.day
    )
    return dt

#should delete all the completed/not completed weekly tasks and if a week has passed they will reappear as unfinished with today's day
def restart_weekly_tasks():
    weekly_not_completed_tasks_and_dates = get_weekly_not_completed_task_dates()
    #print("weekly_not_completed_tasks_and_dates:"+str(weekly_not_completed_tasks_and_dates))
    weekly_completed_tasks_and_dates = get_weekly_completed_task_dates()
    #print("weekly_completed_tasks_and_dates:"+str(weekly_completed_tasks_and_dates))
    all_weekly_and_dates = weekly_not_completed_tasks_and_dates + weekly_completed_tasks_and_dates
    delete_weekly_from_tasks()
    delete_weekly_from_completed_tasks()
    for weekly_task in all_weekly_and_dates:
        task_name = weekly_task["name"]
        task_date = weekly_task["due"]
        dt = datetime.fromisoformat(task_date)
        task_date = dt.date()
        if a_week_passed(task_date):
            today_date = change_to_today(str(task_date))
            task = [task_name, today_date]
            insert_task_into_tasks(task)

def a_week_passed(task_date):
    now = get_now()
    today_date = now.date()
    if today_date >= task_date + timedelta(days=7):
        return True
    return False




# def restart_weekly_tasks():
#     all_weekly_tasks = get_all_weekly_tasks()
#     weekly_tasks_and_dates = get_weekly_completed_task_dates()
#     for weekly_task in all_weekly_tasks:
#         for weekly_task_and_date in weekly_tasks_and_dates:
#             if weekly_task_and_date[0] == weekly_task:
#                 task_date = weekly_task_and_date[1]
#                 today_date = last_week_to_today(task_date)
#                 task = [weekly_task, today_date]
#                 script = """
#             INSERT INTO tasks (
#                 name, due
#             )
#             VALUES (?, ?)
#             """
#                 insert_two(task, script)
#                 #insert_task_table(task)
#     delete_weekly_from_completed_tasks()

# def insert_weekly_task(conn, name):
#     cur = conn.cursor()
#     try:
#         cur.execute(
#             """
#             INSERT INTO weekly_tasks (
#                 name
#             )
#             VALUES (?)
#             """, (name,))
#         conn.commit()
#         return "success"
#     except sqlite3.IntegrityError:
#         print(f"Error: {name} already exists in weekly table")
#         return "duplicate"

def delete_weekly_task(name):
    execute(
        "DELETE FROM weekly_tasks WHERE name = ?",
        (name,),
    )

def delete_weekly_task_table():
    execute("DROP TABLE IF EXISTS weekly_tasks")

def get_all_weekly_tasks():
    rows = fetch_all("SELECT name FROM weekly_tasks")
    return [row["name"] for row in rows]

def get_weekly_task(name):
    result = fetch_one(
        """
        SELECT *
        FROM weekly_tasks
        WHERE name = ?
        """,
        (name,),
    )

    if result is not None:
        print("success task found in weekly table:", result)
    else:
        print("not found in weekly table:", name)

    return result


def get_weekly_late_dates():
    try:
        last_week = get_last_week()

        return fetch_all("""
            SELECT tasks.name, tasks.due
            FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM weekly_tasks
                WHERE tasks.name = weekly_tasks.name
            )
            AND tasks.due < ?
        """, (last_week,))

    except Exception as error:
        print("Error getting weekly task dates:", error)
        return []