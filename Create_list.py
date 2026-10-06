
from Priority import tasks_with_priorities, quadrant_lists, quick_sort_manual
from Tables.Event_Table import get_all_events
from Tables.Food_Table import get_all_food
from Tables.Manual_Sorted_Table import insert_manual_sorted_task, manual_sorted_table_exists, get_manual_sorted_tasks, \
    drop_manual_sorted_table, create_manual_sorted_table, manual_sorted_tasks_has_tasks, delete_manual_sorted_task
from turso_http import fetch_all
from datetime import datetime
from zoneinfo import ZoneInfo



def get_non_matching_tasks():
    rows = fetch_all("""
            SELECT t.*
            FROM tasks t
            WHERE NOT EXISTS (
                SELECT 1
                FROM completed_tasks ct
                WHERE LOWER(TRIM(ct.name)) = LOWER(TRIM(t.name))
            )
        """)
    return rows

def not_completed_tasks():
    not_completed_rows = get_non_matching_tasks()
    resulting_list = [
        [row["name"], row["due"]]
        for row in not_completed_rows
    ]
    return resulting_list

def create_list():
    not_completed_task_list = not_completed_tasks()
    priority_list = tasks_with_priorities(not_completed_task_list)
    events, quad1, quad2, quad3, quad4  = quadrant_lists(priority_list)
    return events, quad1, quad2, quad3, quad4

def get_date(task):
    try:
        task_date = task[2]
        dt = datetime.fromisoformat(task_date)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=ZoneInfo("America/Denver"))
        return dt
    except (ValueError, TypeError):
        raise Exception(f"Invalid date: {task}")

def sort_by_date(quad):
    quad.sort(key=get_date, reverse=True)
    return quad

def get_manual_sort_list():
    events, quad1, quad2, quad3, quad4 = create_list()
    events = sort_by_date(events)
    quad1 = sort_by_date(quad1)
    quad2 = sort_by_date(quad2)
    quad3 = sort_by_date(quad3)
    quad4 = sort_by_date(quad4)

    combo_tasks = quad4 + quad3 + quad2 + quad1 + events

    all_manual_sorted_tasks = get_manual_sorted_tasks()
    all_events_names = get_events_names()
    combo_tasks_no_events_lower = get_combo_tasks_no_events_lower(combo_tasks, all_events_names)
    sorted_names_lower = []
    for task in all_manual_sorted_tasks:
        sorted_names_lower.append(task["name"].lower())

    #drop_manual_sorted_table()
    if not manual_sorted_table_exists() or not manual_sorted_tasks_has_tasks():
        create_manual_sorted_table()
        quick_sort_quad1 = quick_sort_manual(quad1)
        quick_sort_quad2 = quick_sort_manual(quad2)
        quick_sort_quad3 = quick_sort_manual(quad3)
        # quick_sort_quad4 = quick_sort_manual(quad4)
        # print("quick_sort_quad4 finished")
        all_combo = quad4 + quick_sort_quad3 + quick_sort_quad2 + quick_sort_quad1 + events

        for i, quick_task in enumerate(all_combo):
            name = quick_task[1]
            insert_manual_sorted_task(name.lower(), i)

    elif len(sorted_names_lower) != len(combo_tasks_no_events_lower):
        # print(f"len(sorted_names_lower): {len(sorted_names_lower)}")
        # print(f"len(combo_tasks_no_events): {len(combo_tasks_no_events_lower)}")

        # for name in sorted_names_lower:
        #     if name not in combo_tasks_no_events_lower:
        #         if name not in all_events_names:
        #             print(f"name: {name}")

        for i, name in enumerate(combo_tasks_no_events_lower):
            if name.lower() not in sorted_names_lower:
                unsorted_task = name
                position = len(sorted_names_lower) + i
                print(f"unsorted_task: {unsorted_task} and position: {position}")
                insert_manual_sorted_task(unsorted_task, position)
        all_combo = create_all_combo_list(combo_tasks)

    else:
        print("manual sorted tasks exists")
        all_combo = create_all_combo_list(combo_tasks)
    return all_combo


def create_all_combo_list(combo_tasks):
    all_combo = []
    all_manual_sorted_tasks = get_manual_sorted_tasks()
    for quick_sort_task in combo_tasks:
        for task in all_manual_sorted_tasks:
            if quick_sort_task[1].lower() == task["name"].lower():
                priority = quick_sort_task[0]
                name = quick_sort_task[1]
                due = quick_sort_task[2]
                all_combo.append([priority, name, due])
    return all_combo

def get_combo_tasks_no_events_lower(combo_tasks, all_events_names):
    combo_tasks_no_events_lower = []
    for task in combo_tasks:
        task_name_lower = task[1].lower()
        if task_name_lower not in all_events_names:
            combo_tasks_no_events_lower.append(task_name_lower)
    return combo_tasks_no_events_lower

def get_list():
    events, quad1, quad2, quad3, quad4 = create_list()
    return quad4 + quad3 + quad2 + quad1 + events

def get_events_names():
    all_events = get_all_events()
    all_events_names = []
    for event in all_events:
        all_events_names.append(event["name"])
    return all_events_names


