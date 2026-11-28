
from ...utils.Datetime_helper import date_to_datetime
from ...db.Tables.Shared_Table_Functions import create_table, show_table, get_task, get_conn
from ...db.turso_http import fetch_all
from ...db.turso_http import execute

def create_importance_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS importance_tasks (
                name TEXT,
                importance TEXT,
                UNIQUE(name)
            )
        """
    )

def get_missing_importance_tasks():
    rows = fetch_all("""
        SELECT t.name
        FROM tasks t
        LEFT JOIN importance_tasks it
            ON t.name = it.name
        LEFT JOIN events e
            ON t.name = e.name
        LEFT JOIN micro_tasks m
            ON t.name = m.micro_task_name
        WHERE it.name IS NULL
          AND e.name IS NULL
          AND m.micro_task_name IS NULL
    """)

    return [row["name"] for row in rows]



def insert_importance(name, importance):
    result = execute(
        """
        INSERT OR IGNORE INTO importance_tasks (
            name, importance
        )
        VALUES (?, ?)
        """,
        (name, importance),
    )

    if result["affected_row_count"] == 0:
        return "duplicate"

    return "successfully inserted to importance table"



def delete_important_task(name):
    script = "SELECT * FROM importance_tasks WHERE name = ?"

    if get_task(name, script):
        try:
            execute(
                """
                DELETE FROM importance_tasks
                WHERE name = ?
                """,
                (name,),
            )
            print("successfully deleted importance task", name)
        except Exception:
            print("Error: didn't delete importance task", name)
    else:
        print("not in importance tasks:", repr(name))

def edit_importance_task(name, importance):
    execute(
        """
        UPDATE importance_tasks
        SET importance = ?
        WHERE name = ?
        """,
        (importance, name),
    )

def edit_importance_task_name(name, new_name):
    execute(
        """
        UPDATE importance_tasks
        SET name = ?
        WHERE name = ?
        """,
        (new_name, name),
    )

def get_important_task_no_error(name):
    script = "SELECT * FROM importance_tasks WHERE name = ?"
    task = get_task(name, script)
    if task is not None:
        return task
    else:
        return None

def get_important_task(name):
    script = "SELECT * FROM importance_tasks WHERE name = ?"
    task = get_task(name, script)
    if task is not None:
        return task
    else:
        return {"name": name, "importance": "10"}

def get_all_importance_names():
    rows = fetch_all("SELECT name FROM importance_tasks")
    return [row["name"] for row in rows]

def show_important_table():
    show_table("importance_tasks")

