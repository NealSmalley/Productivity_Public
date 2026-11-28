from To_do_list.db.turso_http import execute
from To_do_list.db.Tables.Shared_Table_Functions import create_table, get_task, get_conn, insert_one

def create_repeating_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS repeating_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """
    )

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

def insert_repeating(cmd_task_name):
    script = """
            INSERT INTO repeating_tasks (
                name
            )
            VALUES (?)
            """
    insert_one(cmd_task_name, script)

def delete_repeating_task(name):
    try:
        execute(
            "DELETE FROM repeating_tasks WHERE name = ?",
            (name.strip(),)
        )

        # print("Tasks successfully deleted from repeating table")

    except Exception as error:
        print("Error: task not deleted from repeating table")
        print(error)

def drop_repeating_table():
    execute("DROP TABLE IF EXISTS repeating_tasks")