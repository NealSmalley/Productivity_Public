
from All_Cmds.Helper_cmds import remove_cmd_from_input
from Datetime_helper import date_to_datetime, is_str_datetime, get_now
from Tables.Shared_Table_Functions import insert_two, show_table, get_conn, get_task
from datetime import timedelta, datetime
from zoneinfo import ZoneInfo

from Tables.Task_Table import get_task_date_from_task_table
from turso_http import fetch_all
from turso_http import execute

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

def insert_event(name, date):
    script = """
                INSERT OR IGNORE INTO events (
                    name, date
                )
                VALUES (?, ?)
                """
    insert_two(name, date, script)


def get_all_events():
    return fetch_all("SELECT * FROM events")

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
