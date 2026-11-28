
from To_do_list.utils.Datetime_helper import get_now
from To_do_list.db.Tables.Cur_Date_Table import insert_cur_date, replace_cur_date
from To_do_list.db.Tables.Last_Month_Date_Table import last_month_table, insert_last_month, delete_last_month
from To_do_list.db.Tables.Last_Week_Date_Table import create_last_week_table, insert_last_week, delete_last_week, get_last_week
from To_do_list.db.Tables.Monthly_Table import restart_monthly_tasks, restart_all_past_monthly_tasks
from To_do_list.db.Tables.Shared_Table_Functions import get_date
from datetime import datetime, timedelta
from To_do_list.db.Tables.Daily_Table import restart_all_past_daily_tasks
from To_do_list.db.Tables.Weekly_Table import restart_weekly_tasks, restart_all_past_weekly_tasks

def restart_all_repeats():
    if new_day_checker():
        daily_restart()

    weekly_restart()
    monthly_restart()
    replace_cur_date(get_now())

def new_day_checker():
    cur_date = get_date("SELECT date FROM cur_date LIMIT 1")
    if cur_date is None:
        insert_cur_date(get_now())
        return False
    else:
        dt_obj = datetime.fromisoformat(cur_date)
        last_day = dt_obj.day
        if last_day != get_now().day:
            return True
        else:
            return False

def restart(repeat, restart_func):
    print(f"{repeat} Restart")
    restart_func()

def daily_restart():
    restart("Daily",restart_all_past_daily_tasks())
    
def weekly_restart():
    restart("Weekly",restart_all_past_weekly_tasks())

def monthly_restart():
    restart("Monthly",restart_all_past_monthly_tasks())


