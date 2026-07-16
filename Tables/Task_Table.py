import sqlite3

from Tables.Shared_Table_Functions import get_task


# def insert_no_duplicate_message_task_table(task):
#     conn = sqlite3.connect("tasks.db")
#     name = task[0].strip()
#     due = task[1]
#     cur = conn.cursor()
#     try:
#         cur.execute(
#             """
#             INSERT OR IGNORE INTO tasks (
#                 name, due
#             )
#             VALUES (?, ?)
#             """,
#             (name, due)
#         )
#         conn.commit()
#     finally:
#         conn.close()

def get_daily_not_completed_task_dates():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT tasks.name, tasks.due
            FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM daily_tasks
                WHERE tasks.name = daily_tasks.name
            )
        """)

        rows = cur.fetchall()
        return rows

    except Exception as e:
        print("Error getting daily completed task dates:", e)
        return []

    finally:
        conn.close()


def get_weekly_not_completed_task_dates():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT tasks.name, tasks.due
            FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM weekly_tasks
                WHERE tasks.name = weekly_tasks.name
            )
        """)

        rows = cur.fetchall()
        return rows

    except Exception as e:
        print("Error getting weekly completed task dates:", e)
        return []

    finally:
        conn.close()

def insert_task_table(task):
    conn = sqlite3.connect("tasks.db")
    name = task[0].strip()
    due = task[1]
    cur = conn.cursor()
    try:
        cur.execute(
            """
            INSERT INTO tasks (
                name, due
            )
            VALUES (?, ?)
            """, (name, due))
        conn.commit()
        return "successfully inserted to task table"
    except sqlite3.IntegrityError:
        print(f"Error: {name} already exists in tasks table")
        return "duplicate"
    finally:
        conn.close()

def insert_school_assignment_into_task_table(task):
    conn = sqlite3.connect("tasks.db")
    name = task[0].strip()
    due = task[1]
    cur = conn.cursor()
    try:
        cur.execute(
            """
            INSERT OR IGNORE INTO tasks (
                name, due
            )
            VALUES (?, ?)
            """,
            (name, due)
        )
        conn.commit()
        if cur.rowcount == 0:
            return "duplicate"
        return "successfully inserted to task table"
    finally:
        conn.close()

def get_task_date_from_task_table(name):
    task = get_task_from_task_table(name)
    date = task[1]
    return date

def get_task_from_task_table(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute("SELECT * FROM tasks WHERE name = ?", (name,))
        result = cur.fetchone()
    except:
        conn.rollback()
        raise Exception("no match found in task table")
    finally:
        conn.close()
    return result

def delete_task_from_task_table(task_name):
    print("running delete_task_from_task_table")
    script = "SELECT * FROM tasks WHERE name = ?"
    if get_task(task_name, script):
    #if get_task_from_task_table(task_name):
        conn = sqlite3.connect("tasks.db")
        cur = conn.cursor()
        try:
            cur.execute(
                "DELETE FROM tasks WHERE name = ?",
                (task_name,)
            )
            conn.commit()
        finally:
            conn.close()
        if cur.rowcount == 0:
            print("Error: not deleted from task table")
        else:
            print("success: deleted from task table")
    else:
        print("not found in task table: ", task_name)

def delete_daily_from_tasks():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        print("deleting daily tasks from tasks")
        cur.execute("""
            DELETE FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM daily_tasks
                WHERE tasks.name = daily_tasks.name
            )
        """)
        conn.commit()
    except Exception as e:
        conn.rollback()
        print("Error in delete_daily_from_tasks() : ", e)
    finally:
        conn.close()

def delete_weekly_from_tasks():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        print("deleting weekly tasks from tasks")
        cur.execute("""
            DELETE FROM tasks
            WHERE EXISTS (
                SELECT 1
                FROM weekly_tasks
                WHERE tasks.name = weekly_tasks.name
            )
        """)
        conn.commit()
    except Exception as e:
        conn.rollback()
        print("Error in delete_weekly_from_tasks() : ", e)
    finally:
        conn.close()

def delete_bad_tasks():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        DELETE FROM tasks
        WHERE name IN ('past', 'late')
    """)
    print("deleted rows:", cur.rowcount)

    conn.commit()
    conn.close()

def edit_task_date(task_name, new_due):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    cur.execute("""
        UPDATE tasks
        SET due = ?
        WHERE name = ?
    """, (new_due, task_name))

    conn.commit()
    conn.close()

def edit_task_name(task_name, new_task_name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        UPDATE tasks
        SET name = ?
        WHERE name = ?
    """, (new_task_name, task_name))
    conn.commit()
    conn.close()


def delete_task_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS tasks")
    conn.commit()
    conn.close()


def debug_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    cur.execute("PRAGMA table_info(tasks)")
    print(cur.fetchall())

    conn.close()