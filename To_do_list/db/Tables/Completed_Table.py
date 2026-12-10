from To_do_list.db.Tables.Shared_Table_Functions import create_table, get_task, get_conn, show_table

from To_do_list.db.turso_http import execute, fetch_all, fetch_one

def create_completed_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS completed_tasks (
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """
    )

def edit_completed_task_name(task_name, new_task_name):
    execute(
        """
        UPDATE completed_tasks
        SET name = ?
        WHERE name = ?
        """,
        (new_task_name, task_name),
    )

def get_all_completed_names():
    rows = fetch_all("SELECT name FROM completed_tasks")
    return [row["name"] for row in rows]

def get_all_completed_names_and_dates():
    rows = fetch_all("SELECT name, due FROM completed_tasks")
    return {row["name"]: row["due"] for row in rows}

def get_daily_completed_task_dates():
    try:
        return fetch_all("""
                SELECT completed_tasks.name, completed_tasks.due
                FROM completed_tasks
                WHERE EXISTS (
                    SELECT 1
                    FROM daily_tasks
                    WHERE completed_tasks.name = daily_tasks.name
                )
            """)

    except Exception as e:
        print("Error getting daily completed task dates:", e)
        return []

def get_weekly_completed_task_dates():
    try:
        return fetch_all("""
                SELECT completed_tasks.name, completed_tasks.due
                FROM completed_tasks
                WHERE EXISTS (
                    SELECT 1
                    FROM weekly_tasks
                    WHERE completed_tasks.name = weekly_tasks.name
                )
            """)

    except Exception as e:
        print("Error getting weekly completed task dates:", e)
        return []

def get_weekly_completed_task_rep_dates():
    try:
        return fetch_all("""
                SELECT completed_tasks.name, completed_tasks.due
                FROM completed_tasks
                WHERE EXISTS (
                    SELECT 1
                    FROM weekly_rep_tasks
                    WHERE completed_tasks.name = weekly_rep_tasks.name
                )
            """)

    except Exception as e:
        print("Error getting weekly completed task dates:", e)
        return []

def get_monthly_completed_task_dates():
    try:
        return fetch_all("""
                SELECT completed_tasks.name, completed_tasks.due
                FROM completed_tasks
                WHERE EXISTS (
                    SELECT 1
                    FROM monthly_tasks
                    WHERE completed_tasks.name = monthly_tasks.name
                )
            """)

    except Exception as e:
        print("Error getting monthly completed task dates:", e)
        return []

def get_yearly_completed_task_dates():
    try:
        return fetch_all("""
                SELECT completed_tasks.name, completed_tasks.due
                FROM completed_tasks
                WHERE EXISTS (
                    SELECT 1
                    FROM yearly_tasks
                    WHERE completed_tasks.name = yearly_tasks.name
                )
            """)

    except Exception as e:
        print("Error getting yearly completed task dates:", e)
        return []

def insert_completed_task(task):
    name = task[0]
    due = task[1]

    execute(
        """
        INSERT OR IGNORE INTO completed_tasks (
            name, due
        )
        VALUES (?, ?)
        """,
        (name.strip(), due),
    )

def is_completed_task(name):
    result = fetch_one(
        "SELECT 1 FROM completed_tasks WHERE name = ?",
        (name,),
    )

    return result is not None

def delete_completed_task(name):
    script = "SELECT * FROM completed_tasks WHERE name = ?"

    if get_task(name, script):
        try:
            execute(
                """
                DELETE FROM completed_tasks
                WHERE name = ?
                """,
                (name.strip(),),
            )

            print("Successfully deleted completed task", name)

        except Exception as error:
            print("Error: didn't delete completed task", name)
            print(error)

    # else:
    #     print("Not in completed tasks:", name)

def delete_daily_from_completed_tasks():
    try:
        print("Deleting daily tasks from completed tasks")

        result = execute("""
                DELETE FROM completed_tasks
                WHERE EXISTS (
                    SELECT 1
                    FROM daily_tasks
                    WHERE completed_tasks.name = daily_tasks.name
                )
            """)

        print(
            "Deleted",
            result["affected_row_count"],
            "daily completed task(s)"
        )

    except Exception as error:
        print("Error deleting daily tasks:", error)

def delete_weekly_from_completed_tasks():
    try:
        #print("Deleting weekly tasks from completed tasks")

        result = execute("""
            DELETE FROM completed_tasks
            WHERE EXISTS (
                SELECT 1
                FROM weekly_tasks
                WHERE completed_tasks.name = weekly_tasks.name
            )
        """)

        print(
            "Deleted",
            result["affected_row_count"],
            "weekly completed task(s)"
        )

    except Exception as error:
        print("Error deleting weekly tasks:", error)

def get_task_from_completed_tasks(task_name):
    script = "SELECT * FROM completed_tasks WHERE name = ?"
    task = get_task(task_name, script)
    return task

def delete_weekly_rep_from_completed_tasks():
    try:
        print("Deleting weekly repeating tasks from completed tasks")

        result = execute("""
                DELETE FROM completed_tasks
                WHERE EXISTS (
                    SELECT 1
                    FROM weekly_rep_tasks
                    WHERE completed_tasks.name = weekly_rep_tasks.name
                )
            """)

        print(
            "Deleted",
            result["affected_row_count"],
            "weekly repeating completed task(s)"
        )

    except Exception as error:
        print("Error deleting weekly repeating tasks:", error)

def delete_monthly_from_completed_tasks():
    try:
        print("Deleting monthly tasks from completed tasks")

        result = execute("""
            DELETE FROM completed_tasks
            WHERE EXISTS (
                SELECT 1
                FROM monthly_tasks
                WHERE completed_tasks.name = monthly_tasks.name
            )
        """)

        print(
            "Deleted",
            result["affected_row_count"],
            "monthly completed task(s)"
        )

    except Exception as error:
        print("Error deleting monthly tasks:", error)

def delete_yearly_from_completed_tasks():
    try:
        print("Deleting yearly tasks from completed tasks")

        result = execute("""
            DELETE FROM completed_tasks
            WHERE EXISTS (
                SELECT 1
                FROM yearly_tasks
                WHERE completed_tasks.name = yearly_tasks.name
            )
        """)

        print(
            "Deleted",
            result["affected_row_count"],
            "yearly completed task(s)"
        )

    except Exception as error:
        print("Error deleting yearly tasks:", error)

def drop_completed_table():
    execute("DROP TABLE IF EXISTS completed_tasks")

if __name__ == '__main__':
    show_table("completed_tasks")