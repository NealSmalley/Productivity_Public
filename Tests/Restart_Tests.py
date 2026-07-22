import pytest

from Cmds.Complete_cmds import complete_individual_task, input_complete_task
from Cmds.Delete_cmds import delete_task
from Cmds.New_task_cmds import inserting_new_task, input_new_task
from Custom_todoist import create_cur_date_table, get_now, new_day_checker, daily_restart, weekly_restart
from zoneinfo import ZoneInfo
from datetime import datetime, timedelta
import os


from unittest.mock import patch, call

from Datetime_helper import get_yesterday
from Debug import reset_yesterday_date, reset_last_week_date
from Tables.Completed_Table import get_task_from_completed_tasks
from Tables.Cur_Date_Table import show_cur_date
from Tables.Daily_Table import restart_daily_tasks, get_daily_task
from Tables.Importance_Table import edit_importance_task
from Tables.Last_Week_Date_Table import get_last_week, get_last_week_day_saved, delete_last_week
from Tables.Micro_Task_Table import insert_micro_task_table, delete_micro_task, get_micro_task
from Tables.Monthly_Table import restart_monthly_tasks, get_monthly_task
from Tables.Once_Table import get_once_task
from Tables.Repeating_Table import get_rep_task
from Tables.School_Table import drop_school_table, insert_school_table
from Tables.Shared_Table_Functions import get_date, get_last_day_saved, show_table, insert_one, get_conn
from Tables.Task_Table import get_task_from_task_table
from Tables.Weekly_Table import restart_weekly_tasks, get_weekly_task
from Tests.test_New_Task import test_inserting_task_into_task_table
from turso_http import fetch_one
from turso_http import fetch_all



def test_create_cur_date_table():
    # Create the table
    create_cur_date_table()

    result = fetch_one("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
          AND name = 'cur_date'
    """)

    assert result is not None
    assert result["name"] == "cur_date"

def test_get_now():
    now = get_now()
    assert isinstance(now, datetime)
    assert now.tzinfo is not None
    assert now.tzinfo == ZoneInfo("America/Denver")

def test_all_daily_tasks_reset():
    restart_daily_tasks()

    missing = fetch_all("""
        SELECT d.name
        FROM daily_tasks d
        LEFT JOIN tasks t
            ON d.name = t.name
        WHERE t.name IS NULL
    """)

    assert missing == [], (
        f"In daily tasks but not tasks: "
        f"{[row['name'] for row in missing]}"
    )


def test_last_day_saved_was_reset():
    reset_yesterday_date()
    last_day = get_last_day_saved()
    yesterday = get_yesterday()
    yesterday_day = yesterday.day
    assert yesterday_day == last_day, print("yesterday_day: "+str(yesterday_day)+", last_day: "+str(last_day))
    daily_restart()
    now = get_now()
    today = now.day
    assert (today == get_last_day_saved()), print("today: "+str(today)+", get_last_day_saved(): "+str(get_last_day_saved()))

def test_run_restart_weekly_tasks():
    restart_weekly_tasks()


def test_all_weekly_tasks_reset():
    restart_weekly_tasks()

    missing = fetch_all("""
        SELECT d.name
        FROM weekly_tasks d
        LEFT JOIN tasks t
            ON d.name = t.name
        WHERE t.name IS NULL
    """)

    assert missing == [], (
        f"In weekly tasks but not tasks: "
        f"{[row['name'] for row in missing]}"
    )


def test_last_week_saved_was_reset():
    reset_last_week_date()
    last_week_saved_day = get_last_week_day_saved()
    last_week_date = datetime.now(ZoneInfo("America/Denver")) - timedelta(days=7)
    last_week_day = last_week_date.day
    assert last_week_saved_day == last_week_day, print("last_week_saved_day: "+str(last_week_saved_day)+", last_week_day: "+str(last_week_day))
    weekly_restart()
    now = get_now()
    today = now.day
    assert (today == get_last_week_day_saved()), print("today: " + str(today) + ", get_last_week_day_saved(): " + str(get_last_week_day_saved()))

def test_reset_to_last_saturday():
    now = get_now()
    days = (now.weekday() - 5) % 7
    if days == 0:
        days = 7
    last_saturday = now - timedelta(days=days)
    last_last_saturday = last_saturday - timedelta(days=7)
    delete_last_week()
    script_insert = """
        INSERT OR IGNORE INTO last_week (
            date
        )
        VALUES (?)
        """
    insert_one(last_last_saturday, script_insert)
    show_table("last_week")


def test_restart_monthly_tasks():
    restart_monthly_tasks()

    missing = fetch_all("""
        SELECT d.name
        FROM monthly_tasks d
        LEFT JOIN tasks t
            ON d.name = t.name
        WHERE t.name IS NULL
    """)

    assert missing == [], (
        f"In monthly tasks but not tasks: "
        f"{[row['name'] for row in missing]}"
    )

# def test_edit_importance_task():
#     edit_importance_task("code fix: create before cmd for linked tasks", "2")
#
# def test_delete_task():
#     delete_task(", 'ask which notes should I be reading?")

def test_show_school_table():
    show_table("school_tasks")

def test_show_cur_date_table():
    show_cur_date()

def test_environment_vars():
    print(os.environ.get("TURSO_HTTP_URL"))
    print(os.environ.get("TURSO_AUTH_TOKEN"))



def test_drop_school_table():
    drop_school_table()



# def test_restart_daily_tasks():
#     fake_completed_tasks = [
#         ("Brush teeth", "2026-06-17 08:00:00-06:00"),
#         ("Read scriptures", "2026-06-17 09:00:00-06:00")
#     ]
#
#     with patch("Tables.Backend.get_daily_completed_task_dates") as mock_get_dates, \
#          patch("Tables.Backend.yesterday_to_today") as mock_yesterday_to_today, \
#          patch("Tables.Backend.insert_task_into_tasks") as mock_insert, \
#          patch("Tables.Backend.delete_daily_from_completed_tasks") as mock_delete:
#
#         mock_get_dates.return_value = fake_completed_tasks
#         mock_yesterday_to_today.side_effect = [
#             "2026-06-18 08:00:00-06:00",
#             "2026-06-18 09:00:00-06:00"
#         ]
#
#         restart_daily_tasks()
#
#         mock_get_dates.assert_called_once()
#
#         mock_yesterday_to_today.assert_has_calls([
#             call("2026-06-17 08:00:00-06:00"),
#             call("2026-06-17 09:00:00-06:00")
#         ])
#
#         mock_insert.assert_has_calls([
#             call(["Brush teeth", "2026-06-18 08:00:00-06:00"]),
#             call(["Read scriptures", "2026-06-18 09:00:00-06:00"])
#         ])
#
#         mock_delete.assert_called_once()
