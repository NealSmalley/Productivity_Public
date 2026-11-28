from datetime import datetime
from zoneinfo import ZoneInfo


from To_do_list.db.Tables.Backend import insert_task_into_tasks
from To_do_list.db.Tables.Completed_Table import get_monthly_completed_task_dates, delete_monthly_from_completed_tasks, \
    delete_completed_task
from To_do_list.db.Tables.Shared_Table_Functions import create_table, insert_two, get_conn
from To_do_list.db.Tables.Task_Table import delete_task_from_task_table
from To_do_list.db.turso_http import fetch_one
from To_do_list.db.turso_http import fetch_all
from To_do_list.db.turso_http import execute
from To_do_list.db.Tables.Daily_Table import change_to_today
from To_do_list.utils.Datetime_helper import get_last_month


def create_monthly_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS monthly_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """
    )

def edit_monthly_task_name(task_name, new_task_name):
    execute(
        """
        UPDATE monthly_tasks
        SET name = ?
        WHERE name = ?
        """,
        (new_task_name, task_name),
    )

def restart_all_past_monthly_tasks():
    monthly_completed_tasks_and_dates = get_monthly_completed_task_dates()
    print(f"Monthly completed tasks: {monthly_completed_tasks_and_dates}")
    monthly_late_tasks_and_dates = get_monthly_late_dates()
    print(f"Monthly late tasks: {monthly_late_tasks_and_dates}")
    all_monthly_and_dates = monthly_completed_tasks_and_dates + monthly_late_tasks_and_dates
    print(f"all_monthly_and_dates: {all_monthly_and_dates}")


    for monthly_task in all_monthly_and_dates:
        task_name = monthly_task["name"]
        task_date = monthly_task["due"]
        if is_multiple_of_month(str(task_date)):
            today_date = change_to_today(str(task_date))
            task = [task_name, today_date]
            delete_task_from_task_table(task_name)
            insert_task_into_tasks(task)
            delete_completed_task(task_name)




def is_multiple_of_month(date_str):
    dt = datetime.fromisoformat(date_str)
    today = datetime.now(ZoneInfo("America/Denver"))

    if today < dt:
        return False

    months_passed = (
        (today.year - dt.year) * 12
        + today.month - dt.month
    )

    # Make sure we're exactly on the same day and time
    expected = dt.replace(
        year=dt.year + (dt.month - 1 + months_passed) // 12,
        month=(dt.month - 1 + months_passed) % 12 + 1
    )

    return expected == today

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
    all_monthly_task_names = [row["name"] for row in rows]
    return all_monthly_task_names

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

def get_monthly_late_dates():
    try:
        last_month = get_last_month()
        print(f"last_month: {last_month}")
        return fetch_all("""
            SELECT tasks.name, tasks.due
            FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM monthly_tasks
                WHERE tasks.name = monthly_tasks.name
            )
            AND tasks.due <= ?
        """, (last_month,))

    except Exception as error:
        print("Error getting monthly task dates:", error)
        return []