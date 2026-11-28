from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from dateutil.relativedelta import relativedelta
import re

from ..db.Tables.Cur_Date_Table import get_cur_year


def is_str_datetime(task_date):
    try:
        datetime.fromisoformat(task_date)
        return True
    except (ValueError, TypeError):
        return False
    
def str_to_dt(date_str):
    if isinstance(date_str,str):
        dt = datetime.fromisoformat(date_str)
        dt = dt.astimezone(ZoneInfo("America/Denver"))
        return dt
    else:
        raise Exception(f"date_str is not a string: {date_str}")

def full_to_abre_month(task_date):
    months = {
        "January": "Jan",
        "February": "Feb",
        "March": "Mar",
        "April": "Apr",
        "May": "May",
        "June": "Jun",
        "July": "Jul",
        "August": "Aug",
        "September": "Sep",
        "October": "Oct",
        "November": "Nov",
        "December": "Dec"
    }
    for month, abre in months.items():
        if month in task_date:
            task_date = task_date.replace(month, abre)
            return task_date
        elif abre in task_date:
            return task_date
    raise Exception(f"Month is incorrect: {task_date}")


def date_to_datetime(task_date, task_yr):
    if isinstance(task_date, datetime):
        return task_date
    elif is_str_datetime(task_date):
        return datetime.fromisoformat(task_date)
    elif ("by" in task_date) or ("at" in task_date):
        task_date = full_to_abre_month(task_date)
        task_date_clean = task_date.replace("by ", "").replace("at ", "").replace("am", " am").replace("pm", " pm").replace("MDT","").replace(" MST","").strip()
        try:
            task_date_regx = datetime.strptime(task_date_clean, "%b %d %I:%M %p")

        except ValueError:
            try:
                task_date_regx = datetime.strptime(task_date_clean, "%b %d %I %p")
            except ValueError:
                raise Exception(
                    "Your formatting was wrong. task_date:"
                    + str(task_date)
                    + " task_yr:"
                    + str(task_yr)
                )
        task_date_yr = task_date_regx.replace(year=int(task_yr))
        task_date_time_zone = task_date_yr.replace(tzinfo=ZoneInfo("America/Denver"))
        return task_date_time_zone
    else:
        raise Exception(f"Error: date is incorrect {task_date}")


def extract_month_day_time(new_date):
    new_date = re.sub(r",\s*", ", ", new_date)
    if "," in new_date:
        dt = datetime.strptime(new_date, "%b %d by %I:%M%p, %Y")
    else:
        dt = datetime.strptime(new_date, "%b %d by %I:%M%p")
    dt = dt.replace(year=get_cur_year())
    yr = dt.year
    mon = dt.month
    day = dt.day
    hr = dt.hour
    min = dt.minute
    sec = dt.second
    return yr, mon, day, hr, min, sec

def input_date_to_datetime_str(new_date):
    yr, mon, day, hr, min, sec = extract_month_day_time(new_date)
    return date_to_datetime_each(yr, mon, day, hr, min, sec)

def date_to_datetime_each(yr, mon, day, hr, min, sec):
    datetime_str_date = datetime(
        yr, mon, day, hr, min, sec,
        tzinfo=ZoneInfo("America/Denver")
    )
    return datetime_str_date

def datetime_to_date(dt):
    formatted = dt.strftime("%b %d by %I:%M%p").replace("AM", "am").replace("PM", "pm")
    return formatted

def get_someday():
    return date_to_datetime("Dec 31 by 11:59pm", "9999")

def get_yesterday():
    return datetime.now(ZoneInfo("America/Denver")) - timedelta(days=1)

def get_now():
    now = datetime.now(ZoneInfo("America/Denver"))
    return now

def get_tomorrow():
    tomorrow = datetime.now() + timedelta(days=1)
    return tomorrow

def get_last_week():
    now = datetime.now(ZoneInfo("America/Denver"))- timedelta(days=7)
    return now

def get_last_month():
    now = datetime.now(ZoneInfo("America/Denver")) - relativedelta(months=1)
    return now

def get_last_year():
    now = datetime.now(ZoneInfo("America/Denver")) - relativedelta(years=1)
    return now

