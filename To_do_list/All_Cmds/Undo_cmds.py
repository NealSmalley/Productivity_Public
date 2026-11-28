from To_do_list.db.Tables.Backend import insert_task_into_tasks
from To_do_list.db.Tables.Completed_Table import get_task_from_completed_tasks, delete_completed_task
import time

def undo_complete_task(names):
    for name in names:
        print(f"name: {name}")
        if get_task_from_completed_tasks(name) == None:
            time.sleep(10)
        completed_task = get_task_from_completed_tasks(name)
        print(f"completed_task: {completed_task}")
        completed_name = completed_task["name"]
        completed_due = completed_task["due"]
        if (completed_name is not None) and (completed_due is not None):
            insert_task_into_tasks([completed_name, completed_due])
        else:
            raise Exception(f"complete_name: {completed_name} or due: {completed_due} is None")
        delete_completed_task(completed_name)