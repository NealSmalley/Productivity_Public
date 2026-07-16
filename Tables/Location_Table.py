import sqlite3

from Cmds.Helper_cmds import remove_cmd_from_input
from Tables.Shared_Table_Functions import insert_two


def get_missing_location_tasks():
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT t.name
        FROM tasks t
        LEFT JOIN task_locations tl
            ON t.name = tl.name
        LEFT JOIN events e
            ON t.name = e.name
        WHERE tl.name IS NULL
          AND e.name IS NULL
    """)

    results = [row[0] for row in cur.fetchall()]
    conn.close()
    return results


def get_tasks_by_location(location):
    print("location: "+str(location))
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute("""
            SELECT tl.name, tl.location
            FROM task_locations tl
            LEFT JOIN completed_tasks ct
                ON tl.name = ct.name
            WHERE tl.location = ?
              AND ct.name IS NULL
        """, (location,))

        return cur.fetchall()

    finally:
        conn.close()

def get_task_name_and_location(cmd):
    if "\"" in cmd:
        task_name = cmd.split("\"")[1]
        cmd_no_task_name = cmd.replace(task_name, "")
        location = cmd_no_task_name.split(",")[1].strip()
    else:
        task_name = cmd.split(",")[0].strip()
        location = cmd.split(",")[1].strip()
    return task_name, location


def add_location(cmd, add_location_cmd, add_location_shortcut):
    cmd = remove_cmd_from_input(cmd, add_location_cmd, add_location_shortcut)
    task_name, location = get_task_name_and_location(cmd)
    task = [task_name, location]
    script = """
            INSERT INTO task_locations (
                name, location
            )
            VALUES (?, ?)
            """
    insert_two(task, script)