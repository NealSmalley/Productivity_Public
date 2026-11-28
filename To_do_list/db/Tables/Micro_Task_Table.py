
from ...db.Tables.Shared_Table_Functions import create_table, get_task, get_conn
from ...db.turso_http import execute
from ...db.turso_http import fetch_one
from ...db.turso_http import fetch_all


def create_micro_task_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS micro_tasks (
                micro_task_name TEXT,
                main_task_name TEXT,
                micro_task_date TEXT,
                micro_task_yr TEXT,
                UNIQUE(micro_task_name)
            )
        """,
    )


def edit_main_task_name(task_name, new_task_name):
    execute(
        """
        UPDATE micro_tasks
        SET main_task_name = ?
        WHERE main_task_name = ?
        """,
        (new_task_name, task_name),
    )


def edit_micro_task_name(task_name, new_task_name):
    execute(
        """
        UPDATE micro_tasks
        SET micro_task_name = ?
        WHERE micro_task_name = ?
        """,
        (new_task_name, task_name),
    )

def get_all_micro_and_main_task_names():
    rows = fetch_all("""
            SELECT micro_task_name, main_task_name
            FROM micro_tasks
        """)
    return rows

def insert_micro_task_table(task):
    try:
        micro_name, main_name, micro_date, micro_yr = task
    except ValueError:
        raise Exception("Wrong number of inputs")

    execute(
        """
        INSERT OR IGNORE INTO micro_tasks (
            micro_task_name,
            main_task_name,
            micro_task_date,
            micro_task_yr
        )
        VALUES (?, ?, ?, ?)
        """,
        (micro_name, main_name, micro_date, micro_yr),
    )

def show_micro_task_table():
    rows = fetch_all("SELECT * FROM micro_tasks")

    print("micro table:")
    for row in rows:
        print(row)


def find_micro_tasks_for_main_task(main_name):
    return fetch_all(
        "SELECT * FROM micro_tasks WHERE main_task_name = ?",
        (main_name,),
    )

def is_micro_tasks(task_name):
    result = fetch_one(
        "SELECT 1 FROM micro_tasks WHERE micro_task_name = ?",
        (task_name,),
    )
    return result is not None

def delete_micro_task(task_name):
    script = """
        SELECT *
        FROM micro_tasks
        WHERE micro_task_name = ?
    """

    if get_task(task_name, script):
        result = execute(
            "DELETE FROM micro_tasks WHERE micro_task_name = ?",
            (task_name,),
        )

        if result["affected_row_count"] == 1:
            print("success: micro task deleted:", task_name)
        else:
            print("Error: micro task not deleted:", task_name)
    # else:
    #     print("no micro task found:", task_name)

def edit_micro_task_date(task_name, new_due):
    execute(
        """
        UPDATE micro_tasks
        SET micro_task_date = ?
        WHERE micro_task_name = ?
        """,
        (new_due, task_name),
    )
