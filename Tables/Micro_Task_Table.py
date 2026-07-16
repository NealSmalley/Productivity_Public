import sqlite3

from Tables.Shared_Table_Functions import get_task

def edit_micro_task_name(task_name, new_task_name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        UPDATE micro_tasks
        SET micro_task_name = ?
        WHERE micro_task_name = ?
    """, (new_task_name, task_name))
    conn.commit()
    conn.close()

def insert_micro_task_table(task):
    conn = sqlite3.connect("tasks.db")
    try:
        micro_name, main_name, micro_date, micro_yr = task
    except ValueError:
        raise Exception("Wrong number of inputs")

    cur = conn.cursor()
    cur.execute(
        """
        INSERT OR IGNORE INTO micro_tasks (
            micro_task_name,
            main_task_name,
            micro_task_date,
            micro_task_yr
        )
        VALUES (?, ?, ?, ?)
        """,
        (micro_name, main_name, micro_date, micro_yr)
    )
    conn.commit()

def show_micro_task_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM micro_tasks")
    rows = cur.fetchall()
    print("micro table:")
    for row in rows:
        print(row)
    conn.close()

def get_micro_task(micro_task_name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute(
            """
            SELECT *
            FROM micro_tasks
            WHERE micro_task_name = ?
            """,
            (micro_task_name,)
        )
        print("success: micro task found: ", micro_task_name)
        return cur.fetchone()
    except:
        print("no micro task found: ", micro_task_name)
    finally:
        conn.close()


def find_micro_tasks_for_main_task(main_name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM micro_tasks WHERE main_task_name = ?",
        (main_name,)
    )
    result = cur.fetchall()
    conn.close()
    return result

def is_micro_tasks(task_name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM micro_tasks WHERE micro_task_name = ?", (task_name,))
    result = cur.fetchone()
    conn.close()
    return result is not None

def delete_micro_task(task_name):
    script = """
            SELECT *
            FROM micro_tasks
            WHERE micro_task_name = ?
            """
    if get_task(task_name, script):
    #if get_micro_task(task_name):
        conn = sqlite3.connect("tasks.db")
        cur = conn.cursor()
        try:
            cur.execute(
                "DELETE FROM micro_tasks WHERE micro_task_name = ?", (task_name,)
            )
            conn.commit()
        finally:
            conn.close()
        if cur.rowcount == 0:
            print("success: micro task deleted: ", task_name)
        else:
            print("Error: micro task not deleted: ", task_name)
    else:
        print("no micro task found: ", task_name)

def edit_micro_task_date(task_name, new_due):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    cur.execute("""
        UPDATE micro_tasks
        SET micro_task_date = ?
        WHERE micro_task_name = ?
    """, (new_due, task_name))

    conn.commit()
    conn.close()
