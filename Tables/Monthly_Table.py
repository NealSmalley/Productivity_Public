from datetime import datetime
from zoneinfo import ZoneInfo
from Tables.Completed_Table import get_monthly_completed_task_dates, delete_monthly_from_completed_tasks
from Tables.Shared_Table_Functions import insert_two, get_conn
from turso_http import fetch_one
from turso_http import fetch_all
from turso_http import execute


def edit_monthly_task_name(task_name, new_task_name):
    execute(
        """
        UPDATE monthly_tasks
        SET name = ?
        WHERE name = ?
        """,
        (new_task_name, task_name),
    )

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
                insert_two(monthly_task, today_date, script)
                #insert_task_table(task)
    delete_monthly_from_completed_tasks()

def get_all_monthly_tasks():
    rows = fetch_all("SELECT name FROM monthly_tasks")
    return [row[0] for row in rows]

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
    execute(
        "DELETE FROM monthly_tasks WHERE name = ?",
        (name,),
    )


def delete_monthly_task_table():
    execute("DROP TABLE IF EXISTS monthly_tasks")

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
    try:
        result = fetch_one(
            """
            SELECT *
            FROM monthly_tasks
            WHERE name = ?
            """,
            (name,),
        )

        if result is None:
            print("not found in monthly table:", name)
        else:
            print("success task found in monthly table:", result)

        return result

    except Exception as error:
        print("Error getting monthly task:", error)
        return None