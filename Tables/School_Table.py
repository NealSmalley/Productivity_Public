import sqlite3

def edit_school_task_name(task_name, new_task_name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        UPDATE school_tasks
        SET name = ?
        WHERE name = ?
    """, (new_task_name, task_name))
    conn.commit()
    conn.close()

def create_school_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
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
    conn = sqlite3.connect("tasks.db")
    name, due, assignment_type, score, class_type = task

    cur = conn.cursor()
    cur.execute(
        """
        INSERT OR IGNORE INTO school_tasks (
            name, due, assignment_type, score, class_type
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, due, assignment_type, score, class_type)
    )
    conn.commit()

def find_school_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM school_tasks WHERE name = ?", (name,))
    result = cur.fetchone()
    conn.close()
    return result is not None

def get_school_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM school_tasks WHERE name = ?", (name,))
    task = cur.fetchone()
    conn.close()
    return task

def delete_school_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM school_tasks WHERE name = ?", (name,)
    )
    conn.commit()
    conn.close()

def drop_school_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS school_tasks")
    conn.commit()
    conn.close()