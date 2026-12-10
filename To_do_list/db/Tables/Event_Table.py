
from ...utils.Helper_cmds import remove_cmd_from_input
from ...utils.Datetime_helper import date_to_datetime, is_str_datetime, get_now
from ...db.Tables.Shared_Table_Functions import create_table, insert_multi, insert_two, show_table, get_conn, get_task

from ...db.Tables.Task_Table import get_task_date_from_task_table, get_task_from_task_table
from ...db.turso_http import fetch_all, fetch_one
from ...db.turso_http import execute

def create_events_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS events (
                name TEXT,
                date TEXT,
                time_before TEXT,
                UNIQUE(name)
            )
        """
        # """
        #     ALTER TABLE events
        #     ADD COLUMN time_before TEXT
        # """
    )

def edit_event_date(task_name, new_due):
    execute(
        """
        UPDATE events
        SET date = ?
        WHERE name = ?
        """,
        (new_due, task_name),
    )

def edit_event_time_before(names, time_before):
    for name in names:
        execute(
            """
            UPDATE events
            SET time_before = ?
            WHERE name = ?
            """,
            (time_before, name),
        )

def add_event(cmd, add_event_cmd, add_event_shortcut):
    cmd = remove_cmd_from_input(cmd, add_event_cmd, add_event_shortcut)
    name = cmd
    date = get_task_date_from_task_table(name)

    script = """
            INSERT INTO events (
                name, date
            )
            VALUES (?, ?)
            """
    insert_two(name, date, script)

def insert_event(name, date, time_before):
    script = """
                INSERT OR IGNORE INTO events (
                    name, date, time_before
                )
                VALUES (?, ?, ?)
                """
    insert_multi(script, [name, date, time_before])


def get_all_events():
    return fetch_all("SELECT * FROM events")

def get_event(name):
    result = fetch_one(
        "SELECT * FROM events WHERE name = ?",
        (name,),
    )

    if result is None:
        raise Exception(f"no match found in event table: {name}")

    return result

def get_time_before(name):
    task = get_event(name)
    time_before = task["time_before"]
    return time_before

def delete_event(name):
    script = "SELECT * FROM events WHERE name = ?"

    if get_task(name, script):
        try:
            execute(
                """
                DELETE FROM events
                WHERE name = ?
                """,
                (name.strip(),),
            )
            print("successfully deleted event", name)
        except Exception:
            print("Error: didn't delete event", name)
    else:
        print("not in events:", name)


def drop_events_table():
    execute("DROP TABLE IF EXISTS events")

def show_event_table():
    show_table("events")
