import sqlite3

from Tables.Shared_Table_Functions import get_task


def get_rep_task(name):
    script = """
                SELECT *
                FROM repeating_tasks
                WHERE name = ?
                """
    return get_task(name, script)


def edit_repeating_task_name(task_name, new_task_name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        UPDATE repeating_tasks
        SET name = ?
        WHERE name = ?
    """, (new_task_name, task_name))
    conn.commit()
    conn.close()

def create_repeating_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS repeating_tasks (
            name TEXT,
            UNIQUE(name)
        )
    """)

# def insert_repeating_task(conn, name):
#     cur = conn.cursor()
#     try:
#         cur.execute(
#             """
#             INSERT INTO repeating_tasks (
#                 name
#             )
#             VALUES (?)
#             """, (name,))
#         conn.commit()
#         return "success"
#     except sqlite3.IntegrityError:
#         print(f"Error: {name} already exists in repeating table")
#         return "duplicate"

def delete_repeating_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute(
            "DELETE FROM repeating_tasks WHERE name = ?", (name.strip(),)
        )
        conn.commit()
        print("tasks successfully deleted from repeating table")
    except:
        print("Error: task not deleted from repeating table")
    finally:
        conn.close()

def delete_repeating_task_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS repeating_tasks")
    conn.commit()
    conn.close()