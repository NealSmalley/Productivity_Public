from Tables.Backend import insert_task_into_tasks
from Tables.Completed_Table import get_task_from_completed_tasks, delete_completed_task


def undo_complete_task(name):
    completed_task = get_task_from_completed_tasks(name)
    print(f"completed_task: {completed_task}")
    completed_name = completed_task["name"]
    completed_due = completed_task["due"]
    if (completed_name is not None) and (completed_due is not None):
        insert_task_into_tasks([completed_name, completed_due])
    else:
        raise Exception(f"complete_name: {completed_name} or due: {completed_due} is None")
    delete_completed_task(completed_name)