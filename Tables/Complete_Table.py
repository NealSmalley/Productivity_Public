import sqlite3

from Tables.Shared_Table_Functions import get_task


def edit_completed_task_name(task_name, new_task_name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("""
        UPDATE completed_tasks
        SET name = ?
        WHERE name = ?
    """, (new_task_name, task_name))
    conn.commit()
    conn.close()

def get_daily_completed_task_dates():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT completed_tasks.name, completed_tasks.due
            FROM completed_tasks
            WHERE EXISTS (
                SELECT 1
                FROM daily_tasks
                WHERE completed_tasks.name = daily_tasks.name
            )
        """)

        rows = cur.fetchall()
        return rows

    except Exception as e:
        print("Error getting daily completed task dates:", e)
        return []

    finally:
        conn.close()

def get_weekly_completed_task_dates():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT completed_tasks.name, completed_tasks.due
            FROM completed_tasks
            WHERE EXISTS (
                SELECT 1
                FROM weekly_tasks
                WHERE completed_tasks.name = weekly_tasks.name
            )
        """)

        rows = cur.fetchall()
        return rows

    except Exception as e:
        print("Error getting weekly completed task dates:", e)
        return []

    finally:
        conn.close()

def get_weekly_completed_task_rep_dates():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT completed_tasks.name, completed_tasks.due
            FROM completed_tasks
            WHERE EXISTS (
                SELECT 1
                FROM weekly_rep_tasks
                WHERE completed_tasks.name = weekly_tasks.name
            )
        """)

        rows = cur.fetchall()
        return rows

    except Exception as e:
        print("Error getting weekly completed task dates:", e)
        return []

    finally:
        conn.close()

def get_monthly_completed_task_dates():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT completed_tasks.name, completed_tasks.due
            FROM completed_tasks
            WHERE EXISTS (
                SELECT 1
                FROM monthly_tasks
                WHERE completed_tasks.name = monthly_tasks.name
            )
        """)

        rows = cur.fetchall()
        return rows

    except Exception as e:
        print("Error getting monthly completed task dates:", e)
        return []

    finally:
        conn.close()

def insert_completed_task(task):
    conn = sqlite3.connect("tasks.db")
    name = task[0]
    due = task[1]
    cur = conn.cursor()
    cur.execute(
        """
        INSERT OR IGNORE INTO completed_tasks (
            name, due
        )
        VALUES (?, ?)
        """, (name.strip(), due))
    conn.commit()

def is_completed_task(name):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM completed_tasks WHERE name = ?", (name,))
    result = cur.fetchone()
    conn.close()
    return result is not None

def delete_completed_task(name):
    script = "SELECT * FROM completed_tasks WHERE name = ?"
    if get_task(name, script):
    #if get_completed_task(name):
        conn = sqlite3.connect("tasks.db")
        try:
            cur = conn.cursor()
            cur.execute("""
                DELETE FROM completed_tasks
                WHERE name = ?
            """, (name.strip(),)
            )
            conn.commit()
            print("successfully deleted completed task", name)
        except:
            conn.rollback()
            print("Error: didn't delete completed task", name)
        finally:
            conn.close()
    else:
        print("not in completed tasks: ", name)

def delete_daily_from_completed_tasks():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        print("deleting daily tasks from completed tasks")
        cur.execute("""
            DELETE FROM completed_tasks
            WHERE EXISTS (
                SELECT 1
                FROM daily_tasks
                WHERE completed_tasks.name = daily_tasks.name
            )
        """)
        conn.commit()
    except Exception as e:
        conn.rollback()
        print("Error for daily tasks: ", e)
    finally:
        conn.close()

def delete_weekly_from_completed_tasks():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        print("deleting weekly tasks from completed tasks")
        cur.execute("""
            DELETE FROM completed_tasks
            WHERE EXISTS (
                SELECT 1
                FROM weekly_tasks
                WHERE completed_tasks.name = weekly_tasks.name
            )
        """)
        conn.commit()
    except Exception as e:
        conn.rollback()
        print("Error for weekly tasks: ", e)
    finally:
        conn.close()

def get_task_from_completed_tasks(task_name):
    script = "SELECT * FROM completed_tasks WHERE name = ?"
    task = get_task(task_name, script)
    return task

def delete_weekly_rep_from_completed_tasks():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        print("deleting weekly tasks from completed tasks")
        cur.execute("""
            DELETE FROM completed_tasks
            WHERE EXISTS (
                SELECT 1
                FROM weekly_rep_tasks
                WHERE completed_tasks.name = weekly_rep_tasks.name
            )
        """)
        conn.commit()
    except Exception as e:
        conn.rollback()
        print("Error for weekly tasks: ", e)
    finally:
        conn.close()

def delete_monthly_from_completed_tasks():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        print("deleting monthly tasks from completed tasks")
        cur.execute("""
            DELETE FROM completed_tasks
            WHERE EXISTS (
                SELECT 1
                FROM monthly_tasks
                WHERE completed_tasks.name = monthly_tasks.name
            )
        """)
        conn.commit()
    except Exception as e:
        conn.rollback()
        print("Error for monthly tasks: ", e)
    finally:
        conn.close()


def delete_completed_table():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS completed_tasks")
    conn.commit()
    conn.close()