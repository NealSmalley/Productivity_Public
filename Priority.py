from datetime import datetime, timedelta
import re


from Datetime_helper import date_to_datetime, get_now, is_str_datetime
from Tables.Cur_Date_Table import get_cur_year
from Tables.Event_Table import get_all_events
#from Tables.Importance_Table import get_important_task
from Tables.School_Table import find_school_task, get_school_task, get_all_school_tasks
from Tables.Shared_Table_Functions import get_task
from Tests.Input_helper import new_one_param_short
from turso_http import fetch_all


# def tasks_with_priorities(task_list):
#     print("tasks_with_priorities")
#     default_yr = get_cur_year()
#     tasks_with_priorities_list = []
#     print("task_list for loop")
#     for task in task_list:
#         date = task[1]
#         if date == None:
#             priority = "inf"
#             task.insert(0, priority)
#             continue
#         elif is_str_datetime(date):
#             print("priority_labeler")
#             priority = priority_labeler(task, date, default_yr)
#             tasks_with_priorities_list.append([priority] + task)
#         else:
#
#             raise Exception(f"invalid date: {task}")
#     return tasks_with_priorities_list


#def priority_by_importance():

def is_urgent(priority):
    if priority == "today" or priority == "late":
        return True
    else:
        return False

def is_important(name, importance_by_name):
    task_importance = importance_by_name.get(name)

    if task_importance is None:
        raise Exception(
            f"Error: importance is not found: {name}"
        )

    if not str(task_importance).isdigit():
        raise Exception(
            f"Error: importance is not a number: {task_importance}"
        )

    return int(task_importance) > 1

def get_eisenhower_matrix_quadrant(task, importance_by_name):
    priority_label = task[0]
    task_name = task[1]

    urgent = is_urgent(priority_label)
    important = is_important(task_name, importance_by_name)

    if urgent and important:
        return 1
    elif important:
        return 2
    elif urgent:
        return 3
    else:
        return 4

def get_all_importance_tasks():
    script = """
        SELECT name, importance
        FROM importance_tasks
    """
    return fetch_all(script)

def get_all_importance_by_name():
    rows = get_all_importance_tasks()

    return {
        row["name"]: row["importance"]
        for row in rows
    }

def quadrant_lists(priority_tasks):

    importance_by_name = get_all_importance_by_name()
    events_list = []
    events = get_all_events()
    no_event_tasks = []
    for task in priority_tasks:
        has_event = False
        name = task[1]
        for event in events:
            if name == event["name"]:
                has_event = True
                events_list.append(task)
                break
        if not has_event:
            no_event_tasks.append(task)

    quad_1 = []
    quad_2 = []
    quad_3 = []
    quad_4 = []

    for task in no_event_tasks:
        quadrant = get_eisenhower_matrix_quadrant(task, importance_by_name)

        if quadrant == 1:
            quad_1.append(task)
        elif quadrant == 2:
            quad_2.append(task)
        elif quadrant == 3:
            quad_3.append(task)
        elif quadrant == 4:
            quad_4.append(task)

    return events_list, quad_1, quad_2, quad_3, quad_4

    priority_tasks.sort(
        key=lambda task: get_eisenhower_matrix_quadrant(task, importance_by_name),
        reverse=True
    )

    return priority_tasks

def quick_sort_manual(tasks):
    smaller = []
    larger = []
    if len(tasks) <= 1:
        return tasks

    pivot = tasks[0]
    for task in tasks[1:]:
        if task_is_greater(task, pivot):
            larger.append(task)
        else:
            smaller.append(task)
    return quick_sort_manual(smaller) + [pivot] + quick_sort_manual(larger)

def task_is_greater(task, pivot):
    print(f"Is \"{task[1]}\" greater than \"{pivot[1]}\"?(y/n):")
    result = input().lower()
    if result == "y":
        return True
    elif result == "n":
        return False
    else:
        print(f"I didn't recognize that response: {result}")
        task_is_greater(task, pivot)



def matching_event_task_to_priority_tasks(priority_tasks, event_names):
    for priority_task in priority_tasks:
        priority_name = priority_task[1]
        if priority_name in event_names:
            return priority_task



# def normalize_points(points, task_list):
#     total_score = total_score_cal(task_list)
#     normalized_pts = points/total_score
#     return normalized_pts

def get_school_tasks_by_name():
    rows = get_all_school_tasks()

    return {
        row[0]: row
        for row in rows
    }

def tasks_with_priorities(task_list):
    default_yr = get_cur_year()
    school_tasks_by_name = get_school_tasks_by_name()
    now = get_now()

    tasks_with_priorities_list = []

    for task in task_list:
        date = task[1]

        if date is None:
            tasks_with_priorities_list.append(["inf"] + task)

        elif is_str_datetime(date):
            priority = priority_labeler(
                task,
                date,
                default_yr,
                school_tasks_by_name,
                now,
            )

            tasks_with_priorities_list.append([priority] + task)

        else:
            raise Exception(f"Invalid date: {task}")

    return tasks_with_priorities_list

#Urgent
# today
# late
# tomorrow

#Not Urgent
# 2 days
# 3 days
# future

def priority_labeler(
    task,
    date,
    default_yr,
    school_tasks_by_name,
    now,
):
    task_datetime = date_to_datetime(date, default_yr)
    task_date = task_datetime.date()
    task_name = task[0]
    now_date = now.date()

    diff = (task_date - now_date).days

    if diff == 0:
        return "today"

    if diff < 0:
        school_task = school_tasks_by_name.get(task_name)

        if school_task is None:
            return "late"

        tomorrow = now_date + timedelta(days=1)

        diff_today = diff
        diff_tomorrow = (task_date - tomorrow).days

        late_cost_today = late_weight_calculator(
            school_task,
            diff_today,
        )

        late_cost_tomorrow = late_weight_calculator(
            school_task,
            diff_tomorrow,
        )

        if late_cost_tomorrow == 0 and late_cost_today > 0:
            return "complete drop tomorrow"

        if late_cost_today == 0:
            return "past"

        return "late"

    if diff == 1:
        return "tomorrow"

    if diff == 2:
        return "2 days"

    if diff == 3:
        return "3 days"

    return "future"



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
        if len(task) == 5:
            assign_type = task["assignment_type"]
            class_type = task["class_type"]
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
        else:
            raise Exception(f"task length is wrong {task}")










