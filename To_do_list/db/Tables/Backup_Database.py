from To_do_list.db.turso_http import execute
from To_do_list.db.Tables.Shared_Table_Functions import get_conn


# def create_backup_table():
#     conn = sqlite3.connect("tasks.db")
#     cur = conn.cursor()
#     cur.execute("""
#         CREATE TABLE tasks_backup AS
#         SELECT * FROM tasks
#     """)


def create_backup_table():
    execute("""
        CREATE TABLE IF NOT EXISTS tasks_backup (
            name TEXT,
            due TEXT,
            UNIQUE(name)
        )
    """)

    execute("DELETE FROM tasks_backup")

    execute("""
        INSERT INTO tasks_backup
        SELECT * FROM tasks
    """)