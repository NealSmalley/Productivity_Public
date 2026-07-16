import sqlite3

from Datetime_helper import date_to_datetime
from Tables.Shared_Table_Functions import show_table, get_task


def get_missing_importance_tasks():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT t.name
        FROM tasks t
        LEFT JOIN importance_tasks it
            ON t.name = it.name
        LEFT JOIN events e
            ON t.name = e.name
        LEFT JOIN micro_tasks m
            ON t.name = m.micro_task_name
        WHERE it.name IS NULL
          AND e.name IS NULL AND m.micro_task_name IS NULL
    """)

    results = [row[0] for row in cur.fetchall()]
    conn.close()
    return results



def insert_importance(name, importance):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute(
            """
            INSERT OR IGNORE INTO importance_tasks (
                name, importance
            )
            VALUES (?, ?)
            """,
            (name, importance)
        )
        conn.commit()
        if cur.rowcount == 0:
            return "duplicate"
        return "successfully inserted to importance table"
    finally:
        conn.close()


def delete_important_task(name):
    script = "SELECT * FROM importance_tasks WHERE name = ?"
    if get_task(name, script):
        conn = sqlite3.connect("tasks.db")
        try:
            cur = conn.cursor()
            cur.execute("""
                DELETE FROM importance_tasks
                WHERE name = ?
            """, (name.strip(),)
            )
            conn.commit()
            print("successfully deleted importance task", name)
        except:
            conn.rollback()
            print("Error: didn't delete importance task", name)
        finally:
            conn.close()
    else:
        print("not in importance tasks: ", name)

def edit_importance_task(name, importance):
    delete_important_task(name)
    insert_importance(name, importance)


def get_important_task(name):
    script = "SELECT * FROM importance_tasks WHERE name = ?"
    task = get_task(name, script)
    if task is not None:
        return task
    else:
        return "10"


def show_important_table():
    show_table("importance_tasks")