from turso_http import execute
from Tables.Shared_Table_Functions import get_task, get_conn


def get_rep_task(name):
    script = """
                SELECT *
                FROM repeating_tasks
                WHERE name = ?
                """
    return get_task(name, script)


def edit_repeating_task_name(task_name, new_task_name):
    execute(
        """
        UPDATE repeating_tasks
        SET name = ?
        WHERE name = ?
        """,
        (new_task_name, task_name),
    )

def create_repeating_table():
    execute("""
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
    try:
        execute(
            "DELETE FROM repeating_tasks WHERE name = ?",
            (name.strip(),)
        )

        print("Tasks successfully deleted from repeating table")

    except Exception as error:
        print("Error: task not deleted from repeating table")
        print(error)

def delete_repeating_task_table():
    execute("DROP TABLE IF EXISTS repeating_tasks")