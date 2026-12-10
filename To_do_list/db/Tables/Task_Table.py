from ...utils.Datetime_helper import get_now
from ...db.Tables.Importance_Table import insert_importance
from ...db.turso_http import fetch_all
from ...db.turso_http import execute
from ...db.turso_http import fetch_one
from ...db.Tables.Shared_Table_Functions import create_table, get_task, get_conn, show_table

def create_task_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS tasks (
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """
    )

def get_daily_late_task_with_dates():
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



def get_daily_not_completed_task_dates():
    try:
        return fetch_all("""
            SELECT tasks.name, tasks.due
            FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM daily_tasks
                WHERE tasks.name = daily_tasks.name
            )
        """)

    except Exception as error:
        print("Error getting daily task dates:", error)
        return []


def get_weekly_not_completed_task_dates():
    try:
        return fetch_all("""
            SELECT tasks.name, tasks.due
            FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM weekly_tasks
                WHERE tasks.name = weekly_tasks.name
            )
        """)

    except Exception as e:
        print("Error getting weekly not completed task dates:", e)
        return []

def get_all_tasks_names():
    rows = fetch_all("SELECT name FROM tasks")
    return [row["name"] for row in rows]

def get_all_tasks_names_and_dates():
    rows = fetch_all("SELECT name, due FROM tasks")
    return {row["name"]: row["due"] for row in rows}

def get_all_tasks():
    rows = fetch_all("SELECT name FROM tasks")
    return [row["name"] for row in rows]

def insert_task_table(task):
    name = task[0].strip()
    due = task[1]

    try:
        execute(
            """
            INSERT INTO tasks (
                name, due
            )
            VALUES (?, ?)
            """,
            (name, due),
        )
        return "successfully inserted to task table"

    except RuntimeError as error:
        if "UNIQUE constraint failed" in str(error):
            print(f"Error: {name} already exists in task table")
            return "duplicate"
        else:
            raise


def insert_school_assignment_into_task_table(task):
    name = task[0].strip()
    due = task[1]

    result = execute(
        """
        INSERT OR IGNORE INTO tasks (
            name, due
        )
        VALUES (?, ?)
        """,
        (name, due),
    )

    if result["affected_row_count"] == 0:
        return "duplicate"

    return "successfully inserted to task table"

def get_task_date_from_task_table(name):
    task = get_task_from_task_table(name)
    date = task["due"]
    return date

def get_task_from_task_table(name):
    result = fetch_one(
        "SELECT * FROM tasks WHERE name = ?",
        (name,),
    )

    if result is None:
        raise Exception(f"no match found in task table: {name}")

    return result

def get_task_from_task_table_no_error(name):
    result = fetch_one(
        "SELECT * FROM tasks WHERE name = ?",
        (name,),
    )

    return result

def delete_task_from_task_table(task_name):

    script = "SELECT * FROM tasks WHERE name = ?"

    if get_task(task_name, script):
        result = execute(
            "DELETE FROM tasks WHERE name = ?",
            (task_name,),
        )

        # if result["affected_row_count"] == 1:  # or "rows_affected"
        #     print("success: deleted from task table")
        # else:
        #     print("Error: not deleted from task table")
    # else:
    #     print("not found in task table:", task_name)

def delete_daily_from_tasks():
    try:
        print("deleting daily tasks from tasks")

        execute("""
            DELETE FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM daily_tasks
                WHERE tasks.name = daily_tasks.name
            )
        """)

    except Exception as e:
        print("Error in delete_daily_from_tasks():", e)

def delete_weekly_from_tasks():
    try:
        #print("deleting weekly tasks from tasks")

        execute("""
            DELETE FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM weekly_tasks
                WHERE tasks.name = weekly_tasks.name
            )
        """)

    except Exception as e:
        print("Error in delete_weekly_from_tasks():", e)

def delete_bad_tasks():
    result = execute("""
        DELETE FROM tasks
        WHERE name IN ('past', 'late')
    """)

    print("deleted rows:", result["affected_row_count"])  # or "rows_affected"

def edit_task_date(task_name, new_due):
    execute(
        """
        UPDATE tasks
        SET due = ?
        WHERE name = ?
        """,
        (new_due, task_name),
    )

def edit_task_name(task_name, new_task_name):
    execute(
        """
        UPDATE tasks
        SET name = ?
        WHERE name = ?
        """,
        (new_task_name, task_name),
    )

def edit_task_due(task_name, new_date):
    execute(
        """
        UPDATE tasks
        SET due = ?
        WHERE name = ?
        """,
        (new_date, task_name),
    )

def show_task_table():
    show_table("tasks")

def drop_task_table():
    execute("DROP TABLE IF EXISTS tasks")

def strip_all_tasks():
    tasks = get_all_tasks()
    for name in tasks:
        stripped_name = name.strip()
        print("name: "+str(name))
        print("stripped name: "+str(stripped_name))
        edit_task_name(name, stripped_name)

def remove_space_parentheses_all_tasks():
    tasks = get_all_tasks()
    for name in tasks:
        if "(Project Milestone 2 Part A - Layered Architecture)" in name:
            insert_importance(name, 2)
            # print("name: " + str(name))
            # no_end_parenthesis_space = name.replace(" )", ")")
            # print("no_end_parenthesis_space: "+str(no_end_parenthesis_space))
            # edit_task_name(name, no_end_parenthesis_space)
    #get_all_completed_names()




if __name__ == "__main__":
    remove_space_parentheses_all_tasks()