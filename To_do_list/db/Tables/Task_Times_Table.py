

from To_do_list.db.Tables.Shared_Table_Functions import create_table, show_table
from To_do_list.db.turso_http import execute

#python3 -m To_do_list.db.Tables.Task_Times_Table

def create_task_times_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS task_times (
                name TEXT,
                time TEXT,
                UNIQUE(name)
            )
        """
    )

def insert_time_task(name, time):
    execute(
        """
        INSERT OR IGNORE INTO task_times (
            name, time
        )
        VALUES (?, ?)
        """,
        (name.strip(), time),
    )

def update_time_of_time_task(name, score):
    execute("""
        UPDATE task_times
        SET time = ?
        WHERE name = ?
    """, (score, name))


if __name__ == "__main__":
    create_task_times_table()
    insert_time_task("wash packed lunch container and utensil", "2 minutes")
    insert_time_task("clean all dishes in your side of sink", "2 minutes")
    show_table("task_times")