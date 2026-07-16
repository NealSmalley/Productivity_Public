import sqlite3


def edit_once_task_name(task_name, new_task_name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        UPDATE once_tasks
        SET name = ?
        WHERE name = ?
    """, (new_task_name, task_name))
    conn.commit()
    conn.close()

def insert_once_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute(
            """
            INSERT INTO once_tasks (
                name
            )
            VALUES (?)
            """, (name,))
        conn.commit()
        return "success"
    except sqlite3.IntegrityError:
        print(f"Error: {name} already exists in once table")
        return "duplicate"

def insert_school_assignment_into_once_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute(
            """
            INSERT OR IGNORE INTO once_tasks (
                name
            )
            VALUES (?)
            """, (name,))
        conn.commit()
        if cur.rowcount == 0:
            return "duplicate"
        return "successfully inserted to task table"
    finally:
        conn.close()

def delete_once_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM once_tasks WHERE name = ?", (name,)
    )
    conn.commit()
    conn.close()

def delete_once_task_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS once_tasks")
    conn.commit()
    conn.close()

def get_once_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute(
            """
            SELECT *
            FROM monthly_tasks
            WHERE name = ?
            """,
            (name,)
        )
        result = cur.fetchone()
        print("success task found in monthly table: ", result)
        return result
    except:
        print("not found in monthly table: ", name)
    finally:
        conn.close()