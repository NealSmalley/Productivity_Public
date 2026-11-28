import time

import pytest

from To_do_list.All_Cmds.Complete_cmds import complete_individual_task
from To_do_list.All_Cmds.Delete_cmds import delete_task
from To_do_list.All_Cmds.New_task_cmds import inserting_new_task
from zoneinfo import ZoneInfo
from datetime import datetime, timedelta
import os

from To_do_list.To_do import main
from To_do_list.utils.Datetime_helper import get_yesterday, get_now
from Debug import reset_yesterday_date, reset_last_week_date
from To_do_list.Restart import weekly_restart, daily_restart, new_day_checker, restart_all_repeats
from To_do_list.db.Tables.Completed_Table import insert_completed_task
from To_do_list.db.Tables.Cur_Date_Table import show_cur_date, get_cur_year, insert_cur_date, delete_cur_date, update_cur_date
from To_do_list.db.Tables.Daily_Table import restart_all_past_daily_tasks, get_daily_task, get_all_daily_tasks
from To_do_list.db.Tables.Importance_Table import insert_importance
from To_do_list.db.Tables.Last_Week_Date_Table import get_last_week, get_last_week_day_saved, delete_last_week
from To_do_list.db.Tables.Monthly_Table import restart_monthly_tasks, get_monthly_task, restart_all_past_monthly_tasks, \
    get_all_monthly_tasks
from To_do_list.db.Tables.School_Table import drop_school_table, insert_school_table
from To_do_list.db.Tables.Shared_Table_Functions import get_date, get_last_day_saved, show_table, insert_one, get_conn
from To_do_list.db.Tables.Task_Table import get_all_tasks_names, get_weekly_not_completed_task_dates, show_task_table, \
    get_task_date_from_task_table, get_task_from_task_table
from To_do_list.db.Tables.Weekly_Table import restart_weekly_tasks, get_weekly_task, get_all_weekly_tasks, a_week_passed, \
    restart_all_past_weekly_tasks
from To_do_list.db.Tables.Year_Table import get_all_yearly_tasks, restart_all_past_yearly_tasks
from To_do_list.db.turso_http import fetch_one
from To_do_list.db.turso_http import fetch_all


#run this in terminal to run all tests
#python -m pytest -v Tests/test_Restart.py

#tests for daily restart
def test_new_day_checker():
    yesterday = get_yesterday()
    update_cur_date(yesterday)
    assert new_day_checker() == True


def test_daily_restart_all_past_daily_tasks():
    restart_all_past_daily_tasks()
    all_daily_tasks = get_all_daily_tasks()
    all_tasks = get_all_tasks_names()
    for daily_task in all_daily_tasks:
        if daily_task not in all_tasks:
            raise Exception(f"daily_task {daily_task} is missing from all_tasks")

def test_weekly_restart_all_past_weekly_tasks():
    restart_all_past_weekly_tasks()
    all_weekly_tasks = get_all_weekly_tasks()
    all_tasks = get_all_tasks_names()
    for weekly_task in all_weekly_tasks:
        if weekly_task not in all_tasks:
            raise Exception(f"weekly_task {weekly_task} is missing from all_tasks")


def test_weekly_restart():
    test_weekly_task = "test_weekly_restart"
    delete_task(test_weekly_task)
    now = get_now()
    last_week = now - timedelta(days=7)
    last_week_date = last_week.strftime("%b %-d by %-I:%M%p")
    last_week_date = last_week_date.replace("AM", "am").replace("PM", "pm")
    insert_importance(test_weekly_task, 2)
    last_week_yr = last_week.strftime("%Y")
    inserting_new_task("weekly", test_weekly_task, last_week_date, last_week_yr)
    complete_individual_task(test_weekly_task)
    reset_yesterday_date()
    restart_all_repeats()
    updated_task = get_task_from_task_table(test_weekly_task)
    if updated_task is None:
        raise Exception(f"weekly_task {test_weekly_task} is missing from all_tasks")
    updated_task_date = get_task_date_from_task_table(test_weekly_task)
    if updated_task_date is None:
        raise Exception(f"weekly_task date {test_weekly_task} is missing from all_tasks")
    updated_dt = datetime.fromisoformat(updated_task_date)
    updated_dt = updated_dt.replace(second=0, microsecond=0)
    now = now.replace(second=0, microsecond=0)
    if updated_dt != now:
        raise Exception(f"updated task date {updated_dt} doesn't align with not {now}")
    print("updated_dt: "+str(updated_dt))


def test_monthly_restart_all_past_monthly_tasks():
    restart_all_past_monthly_tasks()
    all_monthly_tasks = get_all_monthly_tasks()
    print(f"all_monthly_tasks: {all_monthly_tasks}")
    all_tasks = get_all_tasks_names()
    for monthly_task in all_monthly_tasks:
        if monthly_task not in all_tasks:
            raise Exception(f"monthly_task {monthly_task} is missing from all_tasks")

def test_yearly_restart_all_past_yearly_tasks():
    restart_all_past_yearly_tasks()
    all_yearly_tasks = get_all_yearly_tasks()
    print(f"all_yearly_tasks: {all_yearly_tasks}")
    all_tasks = get_all_tasks_names()
    for yearly_task in all_yearly_tasks:
        if yearly_task not in all_tasks:
            raise Exception(f"yearly_task {yearly_task} is missing from all_tasks")





# def test_create_cur_date_table():
#     # Create the table
#     # create_cur_date_table()
#
#     result = fetch_one("""
#         SELECT name
#         FROM sqlite_master
#         WHERE type = 'table'
#           AND name = 'cur_date'
#     """)
#
#     assert result is not None
#     assert result["name"] == "cur_date"
#
# def test_get_now():
#     now = get_now()
#     assert isinstance(now, datetime)
#     assert now.tzinfo is not None
#     assert now.tzinfo == ZoneInfo("America/Denver")
#
# def test_all_daily_tasks_reset():
#     restart_all_completed_daily_tasks()
#
#     missing = fetch_all("""
#         SELECT d.name
#         FROM daily_tasks d
#         LEFT JOIN tasks t
#             ON d.name = t.name
#         WHERE t.name IS NULL
#     """)
#     print("missing:", missing)
#
#     assert missing == [], (
#         f"In daily tasks but not tasks: "
#         f"{[row['name'] for row in missing]}"
#     )
#
#
# def test_last_day_saved_was_reset():
#     reset_yesterday_date()
#     last_day = get_last_day_saved()
#     yesterday = get_yesterday()
#     yesterday_day = yesterday.day
#     assert yesterday_day == last_day, print("yesterday_day: "+str(yesterday_day)+", last_day: "+str(last_day))
#     daily_restart()
#     now = get_now()
#     today = now.day
#     assert (today == get_last_day_saved()), print("today: "+str(today)+", get_last_day_saved(): "+str(get_last_day_saved()))
#
#
#
# def test_all_weekly_tasks_reset():
#     task_name = "test_all_weekly_tasks_reset"
#     delete_task(task_name)
#     seven_days_ago = get_now() - timedelta(days=7)
#     formatted = seven_days_ago.strftime("%b %-d by %-I:%M%p")
#     str_task_date = formatted.replace("AM", "am").replace("PM", "pm")
#     inserting_new_task("weekly", task_name, str_task_date, get_cur_year())
#     restart_weekly_tasks()
#     new_date = get_task_date_from_task_table(task_name)
#     now_date = get_now().replace(hour=0, minute=0, second=0, microsecond=0)
#     now_date_string = now_date.strftime("%Y-%m-%d %H:%M:%S")
#     assert new_date == now_date_string
#     delete_task(task_name)
#
#
# def test_last_week_saved_was_reset():
#     reset_last_week_date()
#     last_week_saved_day = get_last_week_day_saved()
#     last_week_date = datetime.now(ZoneInfo("America/Denver")) - timedelta(days=7)
#     last_week_day = last_week_date.day
#     assert last_week_saved_day == last_week_day, print("last_week_saved_day: "+str(last_week_saved_day)+", last_week_day: "+str(last_week_day))
#     weekly_restart()
#     now = get_now()
#     today = now.day
#     assert (today == get_last_week_day_saved()), print("today: " + str(today) + ", get_last_week_day_saved(): " + str(get_last_week_day_saved()))
#
# def test_reset_to_last_saturday():
#     now = get_now()
#     days = (now.weekday() - 5) % 7
#     if days == 0:
#         days = 7
#     last_saturday = now - timedelta(days=days)
#     last_last_saturday = last_saturday - timedelta(days=7)
#     delete_last_week()
#     script_insert = """
#         INSERT OR IGNORE INTO last_week (
#             date
#         )
#         VALUES (?)
#         """
#     insert_one(last_last_saturday, script_insert)
#     show_table("last_week")
#
#
# def test_restart_monthly_tasks():
#     restart_monthly_tasks()
#
#     missing = fetch_all("""
#         SELECT d.name
#         FROM monthly_tasks d
#         LEFT JOIN tasks t
#             ON d.name = t.name
#         WHERE t.name IS NULL
#     """)
#
#     assert missing == [], (
#         f"In monthly tasks but not tasks: "
#         f"{[row['name'] for row in missing]}"
#     )
#
#
# def test_show_school_table():
#     show_table("school_tasks")
#
# def test_show_cur_date_table():
#     show_cur_date()
#
# def test_environment_vars():
#     print(os.environ.get("TURSO_HTTP_URL"))
#     print(os.environ.get("TURSO_AUTH_TOKEN"))
#
#
#
# def test_drop_school_table():
#     drop_school_table()




