
from Datetime_helper import get_now
from Tables.Cur_Date_Table import insert_cur_date, replace_cur_date
from Tables.Last_Month_Date_Table import last_month_table, insert_last_month, delete_last_month
from Tables.Last_Week_Date_Table import create_last_week_table, insert_last_week, delete_last_week, get_last_week
from Tables.Monthly_Table import restart_monthly_tasks, restart_all_past_monthly_tasks
from Tables.Shared_Table_Functions import get_date
from datetime import datetime, timedelta
from Tables.Daily_Table import restart_all_past_daily_tasks
from Tables.Weekly_Table import restart_weekly_tasks, restart_all_past_weekly_tasks
from Display import display


def restart_all_repeats():
    if new_day_checker():
        daily_restart()
        weekly_restart()
        monthly_restart()

        now = get_now()
        replace_cur_date(now)




def new_day_checker():
    now = get_now()
    now_day = now.day
    cur_date = get_date("SELECT date FROM cur_date LIMIT 1")
    #replace_cur_date(now)
    if cur_date is None:
        insert_cur_date(now)
        return False
    else:
        dt_obj = datetime.fromisoformat(cur_date)
        last_day = dt_obj.day
        if last_day != now_day:
            return True
        else:
            return False


def daily_restart():
    print("Daily Restart")
    restart_all_past_daily_tasks()

def weekly_restart():
    print("Weekly Restart")
    restart_all_past_weekly_tasks()

def monthly_restart():
    print("Monthly Restart")
    restart_all_past_monthly_tasks()




def display_refresh(all_priority_lists_sorted):
    display_list = display(all_priority_lists_sorted)
    input_instructions()
    print("input_commands")
    input_commands(display_list)


def refresh_list():

    manual_input_refresh_list(not_completed_task_list)

