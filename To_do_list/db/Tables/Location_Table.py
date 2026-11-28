from To_do_list.db.Tables.Task_Table import get_all_tasks_names
from To_do_list.db.turso_http import execute, fetch_one
from To_do_list.utils.Helper_cmds import remove_cmd_from_input
from To_do_list.db.Tables.Shared_Table_Functions import create_table, insert_two, get_conn
from To_do_list.db.turso_http import fetch_all


def create_location_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS task_locations (
                name TEXT,
                location TEXT,
                UNIQUE(name)
            )
        """,
    )


def input_hide(cmd, hide_cmd, hide_shrt):
    location = remove_cmd_from_input(cmd, hide_cmd, hide_shrt)
    location_specific_display_list = []
    all_tasks_at_location = get_tasks_by_location(location)
    all_tasks = get_all_tasks_names()
    for task in all_tasks:
        if task not in all_tasks_at_location:
            location_specific_display_list.append(task)
    print("location specific display list: "+str(location_specific_display_list))
    return location_specific_display_list



def get_location_task(name):
    result = fetch_one(
        "SELECT * FROM task_locations WHERE name = ?",
        (name,),
    )

    return result

def get_missing_location_tasks():
    rows = fetch_all("""
        SELECT t.name
        FROM tasks t
        LEFT JOIN task_locations tl
            ON t.name = tl.name
        LEFT JOIN events e
            ON t.name = e.name
        WHERE tl.name IS NULL
          AND e.name IS NULL
    """)

    return [row["name"] for row in rows]


def get_tasks_by_location(location):
    #print("location:", location)
    tasks = fetch_all(
        """
        SELECT tl.name, tl.location
        FROM task_locations tl
        LEFT JOIN completed_tasks ct
            ON tl.name = ct.name
        WHERE tl.location = ?
          AND ct.name IS NULL
        """,
        (location,),
    )
    if tasks == []:
        print(f"no tasks found in location: {location}")
    return tasks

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
    insert_task_location(task_name, location)

def insert_task_location(name, location):
    script = """
                INSERT OR IGNORE INTO task_locations (
                    name, location
                )
                VALUES (?, ?)
                """
    insert_two(name, location, script)

def delete_location_task(name):
    if get_location_task(name):
        try:
            execute(
                "DELETE FROM task_locations WHERE name = ?",
                (name,),
            )
        except Exception:
            print("Error: didn't delete task_locations:", name)


def drop_location_table():
    execute("DROP TABLE IF EXISTS task_locations")