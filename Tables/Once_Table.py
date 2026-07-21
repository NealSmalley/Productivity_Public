from turso_http import execute
from turso_http import fetch_one
from Tables.Shared_Table_Functions import get_conn


def edit_once_task_name(task_name, new_task_name):
    execute(
        """
        UPDATE once_tasks
        SET name = ?
        WHERE name = ?
        """,
        (new_task_name, task_name),
    )

def insert_once_task(name):
    try:
        execute(
            """
            INSERT INTO once_tasks (
                name
            )
            VALUES (?)
            """,
            (name,)
        )

        return "success"

    except RuntimeError as error:
        if "UNIQUE constraint failed" in str(error):
            print(f"Error: {name} already exists in once_tasks table")
            return "duplicate"
        else:
            raise

def insert_school_assignment_into_once_task(name):
    result = execute(
        """
        INSERT OR IGNORE INTO once_tasks (
            name
        )
        VALUES (?)
        """,
        (name,)
    )

    if result["affected_row_count"] == 0:
        return "duplicate"

    return "successfully inserted to task table"

def delete_once_task(name):
    execute(
        "DELETE FROM once_tasks WHERE name = ?",
        (name,)
    )

def delete_once_task_table():
    execute("DROP TABLE IF EXISTS once_tasks")

def get_once_task(name):
    result = fetch_one(
        """
        SELECT *
        FROM monthly_tasks
        WHERE name = ?
        """,
        (name,)
    )

    if result is None:
        print("not found in monthly table:", name)
    else:
        print("success task found in monthly table:", result)

    return result

def drop_once_table():
    execute("DROP TABLE IF EXISTS once_tasks")