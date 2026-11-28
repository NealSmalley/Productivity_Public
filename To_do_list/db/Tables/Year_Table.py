from To_do_list.utils.Datetime_helper import get_last_year
from To_do_list.db.Tables.Backend import insert_task_into_tasks
from To_do_list.db.Tables.Completed_Table import get_yearly_completed_task_dates, delete_yearly_from_completed_tasks
from To_do_list.db.Tables.Shared_Table_Functions import create_table
from To_do_list.db.Tables.Task_Table import delete_task_from_task_table
from To_do_list.db.turso_http import fetch_all
from To_do_list.db.Tables.Daily_Table import change_to_today


# def insert_yearly_task(conn, name):
#     cur = conn.cursor()
#     try:
#         cur.execute(
#             """
#             INSERT INTO yearly_tasks (
#                 name
#             )
#             VALUES (?)
#             """, (name,))
#         conn.commit()
#         return "success"
#     except sqlite3.IntegrityError:
#         print(f"Error: {name} already exists in yearly table")
#         return "duplicate"

def create_yearly_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS yearly_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
    )

def get_all_yearly_tasks():
    rows = fetch_all("SELECT name FROM yearly_tasks")
    all_yearly_task_names = [row["name"] for row in rows]
    return all_yearly_task_names

def restart_all_past_yearly_tasks():
    yearly_completed_tasks_and_dates = get_yearly_completed_task_dates()
    print(f"Yearly completed tasks: {yearly_completed_tasks_and_dates}")
    yearly_late_tasks_and_dates = get_yearly_late_dates()
    print(f"Yearly late tasks: {yearly_late_tasks_and_dates}")
    all_yearly_and_dates = yearly_completed_tasks_and_dates + yearly_late_tasks_and_dates
    print(f"all_yearly_and_dates: {all_yearly_and_dates}")


    for yearly_task in all_yearly_and_dates:
        task_name = yearly_task["name"]
        task_date = yearly_task["due"]
        today_date = change_to_today(str(task_date))
        task = [task_name, today_date]
        delete_task_from_task_table(task_name)
        insert_task_into_tasks(task)
    delete_yearly_from_completed_tasks()



def get_yearly_late_dates():
    try:
        last_year = get_last_year()
        print(f"last_year: {last_year}")
        return fetch_all("""
            SELECT tasks.name, tasks.due
            FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM yearly_tasks
                WHERE tasks.name = yearly_tasks.name
            )
            AND tasks.due <= ?
        """, (last_year,))

    except Exception as error:
        print("Error getting monthly task dates:", error)
        return []