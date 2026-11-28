import csv

from To_do_list.Create_list import get_list
# from To_do_extra.bom_daily_tasks import update_daily_scripture_task
from ..db.Tables.Bom_last_scripture_table import get_last_scripture
from ..db.Tables.Completed_Classes_Table import insert_completed_classes_table
from ..db.Tables.Micro_Task_Table import delete_micro_task
from ..db.Tables.Shared_Table_Functions import get_task, insert_two
from ..db.Tables.Task_Table import delete_task_from_task_table

def complete_individual_task(task_name):
    script = "SELECT * FROM tasks WHERE name = ?"
    print(f"task_name: {task_name}")
    task = get_task(task_name, script)
    print(f"task: {task}")
    name = task["name"]
    if name is None:
        raise Exception(f"task name not found: {task_name}")
    due = task["due"]
    if due is None:
        raise Exception(f"task due not found: {due}")
    if task is not None:
        script = """
            INSERT OR IGNORE INTO completed_tasks (
                name, due
            )
            VALUES (?, ?)
            """
        insert_two(name, due, script)
        delete_task_from_task_table(task_name)
    else:
        raise Exception("match for complete task not found: " + str(task))

def cmd_done_task():
    display_list = get_list()
    next_task = display_list.pop()
    name, due = next_task[1:3]
    complete_individual_task(name)
    delete_task_from_task_table(name)
    delete_micro_task(name)

def cmd_multi_complete_task(task_names):
    print(f"task_names: {task_names}")
    for task_name in task_names:
        task_name_strip = task_name.strip()
        print(f"task_name_strip: {task_name_strip}")
        complete_individual_task(task_name_strip)
        # if task_name == get_last_scripture():
        #         print("update_daily_scripture_task running")
        #         update_daily_scripture_task()

def cmd_completed_classes(names):
    insert_completed_classes_table(names)