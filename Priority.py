from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import re

from Datetime_helper import date_to_datetime, get_now
from Tables.Cur_Date_Table import get_cur_year
from Tables.Event_Table import get_all_events, thirty_min_away
from Tables.Importance_Table import get_important_task
from Tables.School_Table import find_school_task, get_school_task
from Tables.Shared_Table_Functions import get_task


def tasks_with_priorities(task_list):
    default_yr = get_cur_year()
    tasks_with_priorities_list = []
    for task in task_list:
        date = task[1]
        if date == None:
            priority = "inf"
            task.insert(0, priority)
            continue
        else:
            priority = priority_labeler(task, date, default_yr)
            tasks_with_priorities_list.append([priority] + task)
    return tasks_with_priorities_list


#def priority_by_importance():

def is_urgent(priority):
    if priority == "today" or priority == "late":
        return True
    else:
        return False

def is_important(name):
    task = get_important_task(name)
    if task is not None:
        task_importance = task[1]
        if task_importance.isdigit():
            importance = int(task_importance)
            if importance > 5:
                return True
            else:
                return False
        else:
            raise Exception("Error: importance is not a number "+str(task))
    else:
        raise Exception("Error: task is non "+str(task))

def get_priority(task):
    #print("task: ", str(task))
    if is_urgent(task[0]) and is_important(task[1]):
        return 0
    elif is_important(task[1]):
        return 1
    elif is_urgent(task[0]):
        return 2
    else:
        return 3



def priority_by_date_sort(priority_tasks):
    default_yr = get_cur_year()
    # priority_tasks.sort(
    #     key=lambda task: date_to_datetime(task[2], default_yr),
    #     reverse=True
    # )

    priority_tasks.sort(
        key=lambda task: get_priority(task),
        reverse=True
    )
    #for task in priority_tasks:
        #print("task: "+str(task))
    #priority_tasks.sort(key=lambda x: rankings[x[0]])
    events = get_all_events()
    event_name = thirty_min_away_event(events)
    priority_task = matching_event_task_to_priority_tasks(priority_tasks, event_name)
    if priority_task != None:
        priority_tasks.remove(priority_task)
        priority_tasks.append(priority_task)

    #if event is 30 min away move it to top of the list
    #
    return priority_tasks

def matching_event_task_to_priority_tasks(priority_tasks, event_name):
    for priority_task in priority_tasks:
        priority_name = priority_task[1]
        if priority_name == event_name:
            return priority_task

def thirty_min_away_event(events):
    for event in events:
        event_name = event[0]
        event_date = event[1]
        if thirty_min_away(event_date):
            return event_name

def normalize_points(points, task_list):
    total_score = total_score_cal(task_list)
    normalized_pts = points/total_score
    return normalized_pts

def priority_labeler(task, date, default_yr):
    task_datetime = date_to_datetime(date, default_yr)
    task_date = task_datetime.date()
    task_name = task[0]
    now = get_now()
    now_date = now.date()
    diff = (task_date - now_date).days
    if diff == 0:
        return "today"
    elif (diff < 0) and find_school_task(task_name):
        school_task = get_task(task_name, "SELECT * FROM school_tasks WHERE name = ?")
        #school_task = get_school_task(task_name)
        tomorrow = (now + timedelta(days=1)).date()
        print("task_date: "+str(task_date))
        print("tomorrow: "+str(tomorrow))
        diff_tomorrow = (task_date - tomorrow).days
        diff_today = (task_date - now_date).days
        late_cost_tomorrow = late_weight_calculator(school_task, diff_tomorrow)
        late_cost_today = late_weight_calculator(school_task, diff_today)
        if (late_cost_tomorrow == 0) and (late_cost_today > 0):
            return "complete drop tomorrow"
        elif (late_cost_today == 0):
            return "past"
        else:
            return "late"
    elif (diff < 0):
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
        raise Exception("Error: different is wrong: "+str(diff)+" task_date: "+str(task_date))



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
        print("specific task: "+str(task))
        assign_type = task[2]
        class_type = task[4]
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
        else:
            classes = [
                "cs312", "phil211", "cs404", "hist205", "swell102"
            ]
            for each_class in classes:
                if each_class.lower() == class_type.lower():
                    return 1
            else:
                raise Exception("class_type not found. class_type:", class_type)










