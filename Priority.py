from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import re


def priority_sort(task_list,website_type):
    priority_tasks = []
    for task in task_list:
        points = task[3]
        date = task[2]
        if date == "":
            #Tempory Removed: for color priority
            #priority = float('inf')
            priority = "inf"
            priority_tasks.append((priority, task))
            continue
        elif date == "none":
            # Tempory Removed: for color priority
            #priority = 0
            priority = "0"
            priority_tasks.append((priority, task))
            continue
        normalized_points = normalize_points(points, task_list)
        #Temporarily Removed: because now using the color system
        #priority = prioritizer(task, date, normalized_points, task_list, website_type)
        priority = prioritizer_color(task, date)
        priority_tasks.append((priority, task))
    #Temporarily Removed: because now using the color system
    #priority_tasks.sort(key=lambda x: x[0], reverse=True)
    priority_tasks_sorted = priority_tasks_sort(priority_tasks)
    return priority_tasks_sorted

def priority_tasks_sort(priority_tasks):
    rankings = {
        "today": 1,
        "complete drop tomorrow": 2,
        "daily": 3,
        "late": 4,
        "sometime today": 5,
        "tomorrow": 6,
        "2 days": 7,
        "3 days": 8,
        "future": 9,
        "inf": 10,
        "past": 11,
        "micro_task": 12,
        "someday maybe": 13
    }
    priority_tasks.sort(key=lambda x: rankings[x[0]])
    return priority_tasks


def normalize_points(points, task_list):
    total_score = total_score_cal(task_list)
    normalized_pts = points/total_score
    return normalized_pts

def prioritizer_color(task, date):
    now, task_date = time_comparison(date)
    diff = (task_date - now).days
    if (diff == 0):
        return "today"
    elif (diff < 0):
        tomorrow = now + timedelta(days=1)
        diff_tomorrow = (task_date - tomorrow).days
        diff_today = (task_date - now).days
        late_cost_tomorrow = late_weight_calculator(task, diff_tomorrow)
        late_cost_today = late_weight_calculator(task, diff_today)
        if (late_cost_tomorrow == 0) and (late_cost_today > 0):
            return "complete drop tomorrow"
        elif (late_cost_today == 0):
            return "past"
        else:
            return "late"
    elif (diff == 1):
        return "tomorrow"
    elif (diff == 2):
        return "2 days"
    elif (diff == 3):
        return "3 days"
    elif (diff > 3):
        return "future"
    else:
        raise Exception("Error: different is wrong")



def prioritizer(task, date, points, task_list, website_type):
    type = task[1]
    cur_date_time = "Mar 22 by 11:59pm"
    "Apr 15 10:00 pm MDT"
    cur_date = datetime.strptime(cur_date_time, "%b %d by %I:%M%p")
    if website_type == "canvas":
        later_date = datetime.strptime(date, "%b %d by %I:%M%p")
    elif website_type == "learningsuite":
        no_time_zone = re.sub(r"\s*(MDT|MST)$", "", date)
        later_date = datetime.strptime(no_time_zone, "%b %d %I:%M %p")
    difference = (later_date - cur_date).days
    # today points
    if difference == 0:
        priority = points / .5
    # future/today points
    elif difference > 0:
        priority = points / difference
    # late points
    elif difference < 0:
        late_weight = late_weight_calculator(task, difference)
        late_points = late_points_calculator(task, difference)
        priority = (late_points / abs(difference)) * (late_weight)
    else:
        raise Exception("something is wrong with cur_date_time or date")
    return priority

def total_score_cal(task_list):
    total_score = 0
    for task in task_list:
        scores = task[3]
        total_score += scores
    return total_score

def late_points_calculator(task, difference):
    points = task[3]
    class_type = task[5]
    if class_type.upper() == "HIST205":
        if difference < -7:
            late_points = points - 10
            return late_points
        else:
            return points
    else:
        return points

def late_weight_calculator(task, difference):
        assign_type = task[1]
        class_type = task[5]
        if class_type.upper() == "CS312":
            if assign_type == "Homework Assignments":
                return 0
            elif assign_type == "Projects":
                if -3 <= difference < 0:
                    return 85
                elif difference < -3:
                    return 0
            else:
                return 0
        elif class_type.upper() == "CS324":
            if (assign_type == "Reading Quizzes") | (assign_type == "Exams") | (assign_type == "Extra Credit"):
                return 0
            else:  # hw and labs
                if -2 <= difference < 0:
                    return .9
                elif -4 < difference < -2:
                    return .8
                else:
                    return .7
        elif class_type.upper() == "CS404":
            if (assign_type == "Reading Summaries") | (assign_type == "Analyses"):
                if 0 > difference >= -6:
                    return difference * -.1
                elif difference < -6:
                    return .6
                else:
                    raise Exception("Error: difference shouldn't be greater or equal to 0")
            else:
                return 0
        elif class_type.upper() == "HIST205":
            return 1
        elif class_type.upper() == "PHIL211":
            return 1
        else:
            raise Exception("class_type:", class_type)

def time_comparison(task_date):
    if task_date != "none":
        task_date_clean = task_date.replace("by ", "").replace("am", " am").replace("pm", " pm").replace("MDT","").replace(" MST","").strip()
        task_date_regx = datetime.strptime(task_date_clean, "%b %d %I:%M %p")
        task_date_yr = task_date_regx.replace(year=datetime.now().year)
        task_date_time_zone = task_date_yr.replace(tzinfo=ZoneInfo("America/Denver"))
        now = datetime.now(ZoneInfo("America/Denver"))
        return now, task_date_time_zone
