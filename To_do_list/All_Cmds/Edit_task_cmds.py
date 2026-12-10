from To_do_list.All_Cmds.Delete_cmds import delete_repeating_type_task, input_delete_task
from To_do_list.All_Cmds.New_task_cmds import insert_to_specific_rep_table
from To_do_list.db.Tables.Event_Table import edit_event_date
from To_do_list.utils.Helper_cmds import remove_cmd_from_input
from To_do_list.utils.Helper_display import print_indented_list
from To_do_list.utils.Datetime_helper import date_to_datetime, input_date_to_datetime_str, get_now
from datetime import datetime, timedelta

import threading
import time

from To_do_list.db.Tables.Completed_Table import edit_completed_task_name
from To_do_list.db.Tables.Daily_Table import edit_daily_task_name
from To_do_list.db.Tables.Importance_Table import edit_importance_task_name
from To_do_list.db.Tables.Manual_Sorted_Table import get_manual_sorted_tasks, move_manual_sorted_task
from To_do_list.db.Tables.Micro_Task_Table import edit_micro_task_date, edit_micro_task_name
from To_do_list.db.Tables.Monthly_Table import edit_monthly_task_name
from To_do_list.db.Tables.Once_Table import edit_once_task_name
from To_do_list.db.Tables.Repeating_Table import edit_repeating_task_name
from To_do_list.db.Tables.School_Table import edit_school_task_name
from To_do_list.db.Tables.Shared_Table_Functions import get_task, insert_two
from To_do_list.db.Tables.Task_Table import edit_task_name, edit_task_date
from To_do_list.db.Tables.Weekly_Table import edit_weekly_task_name

def get_sort_position(sorted_tasks, position_task):
    for task in sorted_tasks:
        if position_task.lower() == task["name"].lower():
            return task["sort_order"]
    raise Exception("sort position not found. position_task: " + str(position_task))

def before(cmd):
    name = cmd[1]
    position_task = cmd[2]
    sorted_tasks = get_manual_sorted_tasks()
    sort_order = get_sort_position(sorted_tasks, position_task)
    print(f"sort order is {sort_order}")
    move_manual_sorted_task(name, sort_order)
    sorted_tasks1 = get_manual_sorted_tasks()
    print("sorted tasks:")
    print_indented_list(sorted_tasks1)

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
    edit_date(task_name, datetime_str_date)

def edit_date(names, date, yr):
    script = "SELECT * FROM tasks WHERE name = ?"
    for name in names:
        received_task = get_task(name, script)
        if received_task:
            dt = date_to_datetime(date, yr)
            edit_task_date(name, dt)
            edit_event_date(name, dt)
            edit_micro_task_date(name, dt)
        else:
            print("Task not found: "+str(name))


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

def rename_task(name, new_name):
    script = "SELECT * FROM tasks WHERE name = ?"
    received_task = get_task(name, script)
    if received_task:
        edit_task_name(name, new_name)
        edit_micro_task_name(name, new_name)
        edit_completed_task_name(name, new_name)
        edit_daily_task_name(name, new_name)
        edit_weekly_task_name(name, new_name)
        edit_monthly_task_name(name, new_name)
        edit_once_task_name(name, new_name)
        edit_repeating_task_name(name, new_name)
        edit_school_task_name(name, new_name)
        edit_importance_task_name(name, new_name)
    else:
        raise Exception(f"Task not found: {name}")

def edit_repeating(name, repeating):
    delete_repeating_type_task(name)
    insert_to_specific_rep_table(name, repeating)