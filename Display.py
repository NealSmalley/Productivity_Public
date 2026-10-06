from datetime import datetime, timedelta

from All_Cmds.Edit_task_cmds import find_and_edit_task
from All_Cmds.Rename import rename_task
from Create_list import get_manual_sort_list
from Datetime_helper import is_str_datetime, get_now, date_to_datetime
from Tables.Completed_Table import is_completed_task, get_task_from_completed_tasks, get_all_completed_names
from Tables.Daily_Table import get_all_daily_tasks
from Tables.Event_Table import get_all_events
from Tables.Micro_Task_Table import get_all_micro_and_main_task_names
from Tables.Ordinal_Occurrence_Table import get_all_ordinal_occurrences, ordinal_occurrence, get_ordinal_occurrence
from Tables.School_Table import get_school_task, get_task_score, get_all_school_tasks, get_all_task_scores, \
    get_all_school_task_names
from Tables.Specific_Time_Table import get_all_specific_time_tasks, get_start_date
from Tables.Task_Table import get_task_from_task_table, get_all_tasks_names, get_all_tasks_names_and_dates
from turso_http import fetch_all
from datetime import timedelta
from Datetime_helper import datetime_to_date
from zoneinfo import ZoneInfo



def match_found(task, omit_list):
    match = False
    for complete in omit_list:
        if task[1][0] == complete:
            match = True
    return match

def too_early(task):
    if task[1][0] == "Journal" or task[1][0] == "Work":
        if task[1][2].hour <= 20:
            return True
        else:
            return False
    elif task[1][0] == "Exercise":
        if task[1][2].hour <= 6:
            return True
        else:
            return False

def micro_tasks(project_name):
    micro_tasks_list = []
    baseline = ("micro_task", ["Baseline",project_name])
    core =  ("micro_task", ["Core",project_name])
    stretch1 = ("micro_task", ["Stretch1",project_name])
    stretch2 = ("micro_task", ["Stretch2",project_name])
    micro_tasks_list.append(baseline)
    micro_tasks_list.append(core)
    micro_tasks_list.append(stretch1)
    micro_tasks_list.append(stretch2)
    return micro_tasks_list

def print_micro_tasks(micro_tasks,display_list):
    if isinstance(micro_tasks, tuple):
        micro_name = micro_tasks[0]
        micro_date = micro_tasks[2]
        micro_date_formatted = display_date(micro_date)
        print("\t   " + str(micro_name) + ", " + str(micro_date_formatted))
        display_list.append(micro_tasks)
    elif isinstance(micro_tasks, list):
        for micro_task in micro_tasks:
            simple_micro = [micro_task]
            print("\t"+str(simple_micro))
            display_list.append(micro_task)

def display_date(date):
    if "-" in date:
        dt = datetime.fromisoformat(date)
        date_formatted = dt.strftime("%B %d, %Y at %I:%M %p")
        return date_formatted
    else:
        return date


def print_color(
    color,
    reset,
    task,
    display_list,
    micro_names,
    micro_and_main,
):
    priority = task[0]
    task_name = task[1]
    date = task[2]

    date_formatted = display_date(date)
    simplified_task = [priority, task_name, date_formatted]

    if task_name in micro_names:
        return

    print(f"{color}{simplified_task}{reset}")
    display_list.append(task)

    micro_tasks = micro_and_main.get(task_name, [])
    if micro_tasks:
        print_micro_tasks(micro_tasks, display_list)

def match_micro_task(micro_task_list):
    complete_micro_task_list = [
        ('micro_task', ['Baseline', "Project Branch and Bound"]),
        ('micro_task', ['Core', "Project Branch and Bound"]),
        ('micro_task', ['Stretch1', "Project Branch and Bound"]),
        ('micro_task', ['Stretch2', "Project Branch and Bound"])
    ]
    new_micro_task_list = []
    for task in micro_task_list:
        if task not in complete_micro_task_list:
            new_micro_task_list.append(task)
    return new_micro_task_list


def occurrence_num(ordinal_occurrence):
    occurrence_list = [
        "first",
        "second",
        "third",
        "fourth",
        "fifth"
    ]
    for occurrence in occurrence_list:
        if occurrence in ordinal_occurrence:
            return occurrence
    raise Exception("number of the ordinal occurrence of the month was not found.")


def occurrence_day(ordinal_occurrence):
    week_days = [
        "monday",
        "tuesday",
        "wednesday",
        "thursday",
        "friday",
        "saturday",
        "sunday",
    ]
    for day in week_days:
        if day in ordinal_occurrence:
            return day
    raise Exception("day of the ordinal occurrence was not found.")

def thirty_min_away(event_date_str):
    event_date = datetime.fromisoformat(event_date_str)
    now = get_now()
    if now >= event_date - timedelta(minutes=30):
        return True
    else:
        return False


def thirty_min_away_events(events):
    display_events = []
    completed_names = get_all_completed_names()
    task_names = get_all_tasks_names()
    task_names_and_dates = get_all_tasks_names_and_dates()
    for event in events:
        event_name = event["name"]
        if event_name in completed_names:
            continue
        elif event_name in task_names:
            task_due = task_names_and_dates[event_name]
            if thirty_min_away(task_due):
                display_events.append(event_name)
    return display_events

def get_all_micro_task_names(all_micro_tasks):
    micro_task_names = {
        row["micro_task_name"]
        for row in all_micro_tasks
    }
    return micro_task_names

def get_micro_tasks_by_main(all_micro_and_main_task_names):
    micro_tasks_by_main = {}

    for row in all_micro_and_main_task_names:
        main_name = row["main_task_name"]

        if main_name not in micro_tasks_by_main:
            micro_tasks_by_main[main_name] = []

        micro_tasks_by_main[main_name].append(row)
    return micro_tasks_by_main

def get_color_priorities():
    colors = {
        "today": "\033[92m",
        "complete drop tomorrow": "\033[91m",
        "late": "\033[96m",
        "sometime today": "\033[96m",
        "tomorrow": "\033[93m",
        "2 days": "\033[36m",
        "3 days": "\033[94m",
        "future": "\033[34m",
        "someday maybe": "\033[34m",
        "daily": "\033[92m",
    }
    return colors

def get_event_names(all_events):
    event_names = []
    for event in all_events:
        event_name = event["name"]
        event_names.append(event_name)
    return event_names

def is_not_occurrence_and_is_occurrence_task(name, all_ordinal_occurrences):
    for ordinal_occurrence_task in all_ordinal_occurrences:
        if name in ordinal_occurrence_task["name"]:
            now = get_now()
            now_year = now.year
            now_month = now.month
            due = ordinal_occurrence_task["due"]
            num = occurrence_num(due)
            day = occurrence_day(due)
            occurrence = ordinal_occurrence(now_year, now_month, day, num)
            if occurrence.date() == now.date():
                return False
            else:
                return True

def is_start_time_task(name, start_time_task):
    if start_time_task["name"] == name:
        return True
    else:
        return False

        start_date = start_time_task["date"]
        return start_date


def is_before_start_time_and_start_time_task(name, all_start_time_tasks, all_daily_tasks):
    for start_time_task in all_start_time_tasks:
        if is_start_time_task(name, start_time_task):
            start_date = start_time_task["date"]
        else:
            continue

        if is_str_datetime(start_date):
            start_dt = datetime.fromisoformat(start_date)
            now = get_now()
        else:
            raise Exception(f"start_date is not a datetime: {start_date}")

        if name in all_daily_tasks:
            if now.hour < start_dt.hour:
                return True
            else:
                return False
        else:
            if now < start_dt:
                return True
            else:
                return False

def separate_overlapping_assignments(combo_list):
    all_names_and_scores = get_all_task_scores()
    all_school_names = get_all_school_task_names()
    # print("all_school_names:")
    # for school_name in all_school_names:
    #     print(school_name)
    # print("all_names_and_scores:", all_names_and_scores)
    dates_and_tasks = {}
    for combo in combo_list:
        name = combo[1]
        date_str = combo[2]
        dt = datetime.fromisoformat(date_str)
        dt = dt.replace(tzinfo=ZoneInfo("America/Denver"))
        day = dt.replace(hour=0, minute=0, second=0, microsecond=0)
        if name in all_school_names:
            # print(f"name: {name}")
            if day in dates_and_tasks:
                score = all_names_and_scores[name]
                # score_dict = get_task_score(name)
                # score = score_dict["score"]
                if score is None:
                    raise Exception(f"score for name is none: {name}")
                tasks = dates_and_tasks[day]
                tasks.append({name: score})
                tasks.sort(key=lambda x: list(x.values())[0])
            else:
                score_dict = get_task_score(name)
                score = score_dict["score"]
                dates_and_tasks[day] = [{name: score}]
    print("len(dates_and_tasks):", len(dates_and_tasks))

    # {date: [{name: score}, {name: score]}
    print("dates_and_tasks")
    for date, tasks in dates_and_tasks.items():
        print("date_and_task: " + str(date) + " " + str(tasks))

    greater_than_three_tasks = {}
    for date, names_and_scores in dates_and_tasks.items():
        if len(names_and_scores) > 3:
            greater_than_three_tasks[date] = names_and_scores

    # print("greater_than_three_tasks")
    # for date, tasks in greater_than_three_tasks.items():
    #     print("greater_than_three_tasks: "+str(date)+" "+str(tasks))

    for date, names_and_scores in greater_than_three_tasks.items():
        for i, name_and_score in enumerate(names_and_scores):
            print("name_and_score: " + str(name_and_score))
            name = next(iter(name_and_score))
            print("name: " + str(name))
            print("date: " + str(date))
            new_date = date - timedelta(days=i)
            new_name = name + " (old date: " + str(datetime_to_date(date) + ")")
            print("new_date:", new_date)
            print("new_name:", new_name)
            find_and_edit_task(name, new_date)
            rename_task(name, new_name)

def get_all_not_completed_micro_names(main_and_micro_reformat):
    if not main_and_micro_reformat:
        return {}
    micro_names = []

    for micro_list in main_and_micro_reformat.values():
        for micro in micro_list:
            micro_names.append(micro)

    if not micro_names:
        return main_and_micro_reformat

    placeholders = ",".join("?" for _ in micro_names)

    result = fetch_all(
        f"SELECT name FROM completed_tasks WHERE name IN ({placeholders})",
        tuple(micro_names),
    )

    completed_names = {row["name"] for row in result}

    not_completed = {}

    for main, micro_list in main_and_micro_reformat.items():
        not_completed[main] = []

        for micro in micro_list:
            if micro not in completed_names:
                not_completed[main].append(micro)

    return not_completed

def get_not_completed_micro_tasks_by_main(micro_tasks_by_main,micro_task_names):
    new_micro_tasks_by_main = {}
    micro_tasks_by_main = []
    for main,micro_and_main_list in micro_tasks_by_main:
        micro_and_main_dict = micro_and_main_list[0]
        micro_name = micro_and_main_dict["micro_task_name"]
        if micro_name in micro_task_names:
            micro_and_main_dict.append(micro_tasks_by_main)
    return new_micro_tasks_by_main



def reformat_main_and_micro_tasks(all_micro_and_main_task_names):
    main_and_micro = {}
    for dict in all_micro_and_main_task_names:
        main = dict["main_task_name"]
        micro = dict["micro_task_name"]
        if main not in main_and_micro:
            main_and_micro[main] = [micro]
        elif main in main_and_micro:
            main_and_micro[main].append(micro)
    return main_and_micro


def get_all_micro_names(main_and_micro):
    micro_names = []
    for main, micros in main_and_micro.items():
        micro_names.extend(micros)
    return micro_names

def get_not_completed_main_and_micro(main_and_micro, micro_names):
    new_main_and_micro = {}
    for main, micros in main_and_micro.items():
        for micro in micros:
            if micro in micro_names:
                new_main_and_micro[main] = micro
    return new_main_and_micro





def display():
    combo_list = get_manual_sort_list()
    # print("combo_list:")
    # print("len(combo_list):", len(combo_list))

    # separate_overlapping_assignments(combo_list)

    display_list = []

    all_start_time_tasks = get_all_specific_time_tasks()

    all_micro_and_main_task_names = get_all_micro_and_main_task_names()
    main_and_micro_reformat = reformat_main_and_micro_tasks(all_micro_and_main_task_names)
    main_and_micro = get_all_not_completed_micro_names(main_and_micro_reformat)
    micro_names = get_all_micro_names(main_and_micro)

    colors = get_color_priorities()

    all_daily_tasks = get_all_daily_tasks()
    all_ordinal_occurrences = get_all_ordinal_occurrences()
    all_events = get_all_events()
    event_names = get_event_names(all_events)

    approaching_events = thirty_min_away_events(all_events)

    for task in combo_list:
        priority = task[0]
        name = task[1]

        if name in event_names and name not in approaching_events:
            continue

        if is_before_start_time_and_start_time_task(name, all_start_time_tasks, all_daily_tasks):
            continue

        if is_not_occurrence_and_is_occurrence_task(name, all_ordinal_occurrences):
            continue

        if name in micro_names:
            continue

        color = colors.get(priority)

        if color is not None:
            print_color(
                color,
                "\033[0m",
                task,
                display_list,
                micro_names,
                main_and_micro,
            )

    return display_list

# def display(combo_list):
#     display_list = []
#     first_task = 0
#     for task in combo_list:
#         if task[0] == "today":
#             print_color("\033[92m","\033[0m",task,first_task,display_list)
#         elif task[0] == "complete drop tomorrow":
#             print_color("\033[91m", "\033[0m", task, first_task,display_list)
#         elif task[0] == "daily":
#             # if daily_match(task):
#             #     continue
#             if too_early(task):
#                 continue
#             else:
#                 print_color("\033[92m", "\033[0m", task, first_task,display_list)
#         elif task[0] == "late":
#             print_color("\033[96m", "\033[0m", task, first_task,display_list)
#         elif task[0] == "sometime today":
#             print_color("\033[96m", "\033[0m", task, first_task,display_list)
#         elif task[0] == "tomorrow":
#             print_color("\033[93m", "\033[0m", task, first_task,display_list)
#         elif task[0] == "2 days":
#             print_color("\033[36m", "\033[0m", task, first_task,display_list)
#         elif task[0] == "3 days":
#             print_color("\033[94m", "\033[0m", task, first_task,display_list)
#         elif task[0] == "future":
#             print_color("\033[34m", "\033[0m", task, first_task,display_list)
#         elif task[0] == "someday maybe":
#             print_color("\033[34m", "\033[0m", task, first_task,display_list)
#     return display_list
