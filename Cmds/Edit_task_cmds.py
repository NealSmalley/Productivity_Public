from Cmds.Delete_cmds import input_delete_task
from Cmds.Helper_cmds import remove_cmd_from_input
from Datetime_helper import input_date_to_datetime_str, get_now
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import threading
import time

from Tables.Completed_Table import edit_completed_task_name
from Tables.Daily_Table import edit_daily_task_name
from Tables.Micro_Task_Table import edit_micro_task_date, edit_micro_task_name
from Tables.Monthly_Table import edit_monthly_task_name
from Tables.Once_Table import edit_once_task_name
from Tables.Repeating_Table import edit_repeating_task_name
from Tables.School_Table import edit_school_task_name
from Tables.Shared_Table_Functions import get_task, insert_two
from Tables.Task_Table import edit_task_name, edit_task_date
from Tables.Weekly_Table import edit_weekly_task_name


def input_rename_task(cmd, rename_cmd, rename_shortcut):
    cmd = remove_cmd_from_input(cmd, rename_cmd, rename_shortcut)
    og_task = cmd.split(",")[0].strip()
    new_task = cmd.split(",")[1].strip()
    #received_task = get_task_from_task_table(og_task)
    script = "SELECT * FROM tasks WHERE name = ?"
    received_task = get_task(og_task, script)
    if received_task:
        edit_task_name(og_task, new_task)
        edit_micro_task_name(og_task, new_task)
        edit_completed_task_name(og_task, new_task)
        edit_daily_task_name(og_task, new_task)
        edit_weekly_task_name(og_task, new_task)
        edit_monthly_task_name(og_task, new_task)
        edit_once_task_name(og_task, new_task)
        edit_repeating_task_name(og_task, new_task)
        edit_school_task_name(og_task, new_task)
    else:
        raise Exception("Task not found")

def input_edit_date(cmd, edit_cmd, edit_date_shortcut):
    cmd = remove_cmd_from_input(cmd, edit_cmd, edit_date_shortcut)
    task_name = cmd.split(",")[0]
    new_date = cmd.split(",", 1)[1].strip()
    datetime_str_date = input_date_to_datetime_str(new_date)
    find_and_edit_task(task_name, datetime_str_date)

def find_and_edit_task(task_name, datetime_str_date):
    script = "SELECT * FROM tasks WHERE name = ?"
    received_task = get_task(task_name, script)
    # received_task = get_task_from_task_table(task_name)
    if received_task:
        edit_task_date(task_name, datetime_str_date)
        edit_micro_task_date(task_name, datetime_str_date)
    else:
        print("Task not found: "+str(task_name))


def input_waiting_for(cmd, wait_cmd, wait_shortcut):
    cmd = remove_cmd_from_input(cmd, wait_cmd, wait_shortcut)
    cmd_task_name = cmd.split(",")[0].strip()
    min = int(cmd.split(",")[1].strip())
    input_delete_task(cmd_task_name)
    sec = min * 60
    hr = (min/60)+(1/60)
    now = get_now()
    later = now + timedelta(hours=hr)
    date_str = now.strftime("%b %d")
    time_str = later.strftime("%I:%M%p").replace(" 0"," ").lower()
    cmd = cmd_task_name+(", "+date_str+" by "+time_str)
    threading.Thread(target=delayed_task, args=(sec,cmd)).start()

def delayed_task(sec):
    time.sleep(sec)
    print("Restart Script New Task Which was Waited on Finished")
    #input_new_task(cmd)

