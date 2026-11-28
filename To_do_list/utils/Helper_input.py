

from datetime import timedelta, datetime
from zoneinfo import ZoneInfo

from To_do_list.db.Tables.Cur_Date_Table import get_cur_year
from To_do_list.db.Tables.Task_Table import get_task_date_from_task_table
from To_do_list.utils.Datetime_helper import get_now, str_to_dt
from To_do_list.utils.Helper_cmds import get_rep_dict, remove_cmd_from_input, starts_with_either_cmd



def get_cmd_and_shortcuts():
    cmd_std_shrt = {
        "backup": "bu "
    }
    return cmd_std_shrt

def cmd_repetition(cmd):
    print(f"cmd: {cmd}")
    cmd_type = cmd+":"
    reps = get_rep_dict()
    for std,shrt in reps.items():
        if starts_with_either_cmd(cmd_type,std,shrt):
            return std
    raise Exception("Repetition not found: "+str(cmd_type))

def delete_cmd_repetition(cmd):
    reps = get_rep_dict()

    for std, shrt in reps.items():
        if cmd.startswith(std):
            return cmd.replace(std, "", 1).lstrip(", ")
        elif cmd.startswith(shrt):
            return cmd.replace(shrt, "", 1).lstrip(", ")
    raise Exception("Repetition not found inorder to delete: "+str(cmd))

def new_day_shortcuts(number, task_hr, task_min, task_sec):
    today = datetime.now(ZoneInfo("America/Denver"))
    days_until_saturday = (number - today.weekday()) % 7
    next_saturday_wrong_time = today + timedelta(days=days_until_saturday)
    date = next_saturday_wrong_time.replace(hour=task_hr, minute=task_min, second=task_sec)
    return date

def cmd_date_yr(cmd_date, cmd_yr, name):
    now = get_now()
    yr = get_cur_year()
    if cmd_date.startswith("today"):
        date = now.replace(hour=23, minute=59)
    elif cmd_date.lower().startswith("tomorrow"):
        task_date = get_task_date_from_task_table(name)
        task_dt = str_to_dt(task_date)
        task_hr = task_dt.hour
        task_min = task_dt.minute
        task_sec = task_dt.second
        date_wrong_time = now + timedelta(days=1)
        date = date_wrong_time.replace(hour=task_hr, minute=task_min, second=task_sec)
    elif cmd_date.lower().startswith("someday maybe"):
        date = "Dec 31 by 11:59pm"
        yr = "9999"
    elif cmd_date.lower().startswith("next"):
        task_date = get_task_date_from_task_table(name)
        task_dt = str_to_dt(task_date)
        task_hr = task_dt.hour
        task_min = task_dt.minute
        task_sec = task_dt.second
        day_dict = {
            "monday" : 0,
            "tuesday" : 1,
            "wednesday" : 2,
            "thursday" : 3,
            "friday" : 4,
            "saturday" : 5,
            "sunday" : 6
        }
        for day,num in day_dict.items():
            if day in cmd_date.lower():
                date = new_day_shortcuts(num, task_hr, task_min, task_sec)
    elif any(char.isdigit() for char in cmd_date):
        date = cmd_date
        if cmd_yr is not None:
            yr = cmd_yr
    else:
        raise Exception("date, yr and date_shortcut not found: "+str(cmd_date))
    return date,yr

def one_param(cmd, std_cmd, shrt_cmd):
    cmd_type = std_cmd.replace(":", "")
    name = remove_cmd_from_input(cmd, std_cmd, shrt_cmd)
    return [cmd_type, name]





def find_cmd_rep(cmd, normal_and_shrt):
    
    rep_dict = get_rep_dict()
    for std, shrt in normal_and_shrt.items():
        print(f"shrt: {shrt}")
        if cmd.startswith(std):
            cmd_no_type = cmd.replace(std, "")
            for std_rep, _ in rep_dict.items():
                if cmd_no_type.startswith(std_rep):
                    return std_rep
        elif cmd.startswith(shrt):
            cmd_no_type = cmd.replace(shrt, "")
            for std_rep, shrt_rep in rep_dict.items():
                if cmd_no_type.startswith(shrt_rep):
                    return std_rep
    raise Exception(f"Command repetition not found in: {cmd}")
                





