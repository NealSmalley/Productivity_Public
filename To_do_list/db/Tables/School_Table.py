from ...db.turso_http import fetch_one, fetch_all
from ...db.turso_http import execute
from ...db.Tables.Shared_Table_Functions import get_conn


def edit_school_task_name(task_name, new_task_name):
    execute(
        """
        UPDATE school_tasks
        SET name = ?
        WHERE name = ?
        """,
        (new_task_name, task_name),
    )

def create_school_table():
    execute("""
        CREATE TABLE IF NOT EXISTS school_tasks (
            name TEXT,
            due TEXT,
            assignment_type TEXT,
            score TEXT,
            class_type TEXT,
            UNIQUE(name)
        )
    """)

def insert_school_table(task):
    name, due, assignment_type, score, class_type = task

    execute(
        """
        INSERT OR IGNORE INTO school_tasks (
            name, due, assignment_type, score, class_type
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, due, assignment_type, score, class_type),
    )

def update_score(name, score):
    execute("""
        UPDATE school_tasks
        SET score = ?
        WHERE name = ?
    """, (score, name))

def update_class_type(name, class_type):
    execute("""
            UPDATE school_tasks
            SET class_type = ?
            WHERE name = ?
        """, (class_type, name))

def update_due(name, due):
    execute("""
            UPDATE school_tasks
            SET due = ?
            WHERE name = ?
        """, (due, name))

def get_all_school_tasks():
    result = execute(
        "SELECT * FROM school_tasks",
        []
    )

    return result

def get_all_school_task_names():
    result = fetch_all(
        "SELECT name FROM school_tasks"
    )
    return [row["name"] for row in result]

def find_school_task(name):
    result = fetch_one(
        "SELECT 1 FROM school_tasks WHERE name = ?",
        (name,),
    )
    return result is not None

def get_school_task(name):
    return fetch_one(
        "SELECT * FROM school_tasks WHERE name = ?",
        (name,),
    )

def get_all_task_scores():
    tasks = fetch_all(
        "SELECT name, score FROM school_tasks"
    )
    return {task["name"]: task["score"] for task in tasks}

def get_task_score(name):
    return fetch_one(
        "SELECT score FROM school_tasks WHERE name = ?",
        (name,),
    )

def delete_school_task(name):
    execute(
        "DELETE FROM school_tasks WHERE name = ?",
        (name,),
    )

def drop_school_table():
    execute("DROP TABLE IF EXISTS school_tasks")