import sqlite3

# def create_backup_table():
#     conn = sqlite3.connect("tasks.db")
#     cur = conn.cursor()
#     cur.execute("""
#         CREATE TABLE tasks_backup AS
#         SELECT * FROM tasks
#     """)


def create_backup_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks_backup (
            name TEXT,
            due TEXT,
            UNIQUE(name)
        )
    """)
    cur.execute("DELETE FROM tasks_backup")
    cur.execute("""
        INSERT INTO tasks_backup
        SELECT * FROM tasks
    """)
    conn.commit()
    conn.close()