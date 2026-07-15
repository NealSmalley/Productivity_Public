from datetime import datetime

from Tables.Complete_Table import is_completed_task
from Tables.Micro_Task_Table import find_micro_tasks_for_main_task, is_micro_tasks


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
            micro_name = micro_task[0]
            is_completed = is_completed_task(micro_name)
            if not is_completed:
                micro_date = micro_task[2]
                micro_date_formatted = display_date(micro_date)
                simple_micro = [micro_name, micro_date_formatted]
                print("\t"+str(simple_micro))
                display_list.append(micro_task)

def display_date(date):
    if "-" in date:
        dt = datetime.fromisoformat(date)
        date_formatted = dt.strftime("%B %d, %Y at %I:%M %p")
        return date_formatted
    else:
        return date


def print_color(color,reset,task,first_task,display_list):
    priority = task[0]
    task_name = task[1]
    date = task[2]
    date_formatted = display_date(date)
    simplified_task = [priority,task_name,date_formatted]

    if not is_micro_tasks(task_name):
        print(f"{color}{simplified_task}{reset}")
        display_list.append(task)
        micro_tasks = find_micro_tasks_for_main_task(task_name)
        if micro_tasks:
            print_micro_tasks(micro_tasks, display_list)


    # first_task += 1
    # if task[1][1] == "Projects" and first_task == 1:
    #     project_name = task[1][0]
    #     micro_task_list = micro_tasks(project_name)
    #     new_micro_task_list = match_micro_task(micro_task_list)
    #     print_micro_tasks(new_micro_task_list, display_list)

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

def display(combo_list):
    display_list = []
    first_task = 0
    for task in combo_list:
        if task[0] == "today":
            print_color("\033[92m","\033[0m",task,first_task,display_list)
        elif task[0] == "complete drop tomorrow":
            print_color("\033[91m", "\033[0m", task, first_task,display_list)
        elif task[0] == "daily":
            # if daily_match(task):
            #     continue
            if too_early(task):
                continue
            else:
                print_color("\033[92m", "\033[0m", task, first_task,display_list)
        elif task[0] == "late":
            print_color("\033[96m", "\033[0m", task, first_task,display_list)
        elif task[0] == "sometime today":
            print_color("\033[96m", "\033[0m", task, first_task,display_list)
        elif task[0] == "tomorrow":
            print_color("\033[93m", "\033[0m", task, first_task,display_list)
        elif task[0] == "2 days":
            print_color("\033[36m", "\033[0m", task, first_task,display_list)
        elif task[0] == "3 days":
            print_color("\033[94m", "\033[0m", task, first_task,display_list)
        elif task[0] == "future":
            print_color("\033[34m", "\033[0m", task, first_task,display_list)
        elif task[0] == "someday maybe":
            print_color("\033[34m", "\033[0m", task, first_task,display_list)
    return display_list
