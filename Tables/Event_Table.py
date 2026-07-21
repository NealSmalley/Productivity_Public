
from Cmds.Helper_cmds import remove_cmd_from_input
from Datetime_helper import date_to_datetime, is_str_datetime, get_now
from Tables.Shared_Table_Functions import insert_two, show_table, get_conn
from datetime import timedelta, datetime
from zoneinfo import ZoneInfo

from Tables.Task_Table import get_task_date_from_task_table
from turso_http import fetch_all
from turso_http import execute

def add_event(cmd, add_event_cmd, add_event_shortcut):
    cmd = remove_cmd_from_input(cmd, add_event_cmd, add_event_shortcut)
    name = cmd
    date = get_task_date_from_task_table(name)

    task = [name, date]
    script = """
            INSERT INTO events (
                name, date
            )
            VALUES (?, ?)
            """
    insert_two(name, date, script)

def get_all_events():
    return fetch_all("SELECT * FROM events")

def drop_events_table():
    execute("DROP TABLE IF EXISTS events")

def thirty_min_away(event_date_str):
    event_date = datetime.fromisoformat(event_date_str)
    now = get_now()
    if abs(event_date - now) <= timedelta(minutes=30):
        return True

def show_event_table():
    show_table("events")
