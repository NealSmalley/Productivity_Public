from Cmds.Helper_cmds import remove_cmd_from_input
from Tables.Completed_Table import delete_completed_task
#from Tables.Complete_Table import insert_completed_task, delete_from_completed_tasks
from Tables.Micro_Task_Table import delete_micro_task
from Tables.Shared_Table_Functions import get_task, insert_two
from Tables.Task_Table import delete_task_from_task_table


def input_done_task(display_list):
    next_task = display_list.pop()
    name = next_task[1]
    due = next_task[2]
    script = """
        INSERT OR IGNORE INTO completed_tasks (
            name, due
        )
        VALUES (?, ?)
        """
    insert_two(name, due, script)
    #insert_completed_task(next_task)
    delete_task_from_task_table(name)
    delete_micro_task(name)

def input_multi_complete_task(cmd, multi_complete_cmd, multi_complete_shortcut):
    task_names = remove_cmd_from_input(cmd, multi_complete_cmd, multi_complete_shortcut)
    for task_name in task_names.split(","):
        print("task name: "+str(task_name))
        complete_individual_task(task_name)

def input_complete_task(cmd, complete_cmd, complete_shortcut):
    task_name = remove_cmd_from_input(cmd, complete_cmd, complete_shortcut)
    complete_individual_task(task_name)

def complete_individual_task(task_name):
    script = "SELECT * FROM tasks WHERE name = ?"
    task = get_task(task_name, script)
    name = task["name"]
    due = task["due"]
    # task = get_task_from_task_table(task_name)
    if task is not None:
        script = """
            INSERT OR IGNORE INTO completed_tasks (
                name, due
            )
            VALUES (?, ?)
            """
        insert_two(name, due, script)
        # insert_completed_task(task)
        delete_task_from_task_table(task_name)
        #delete_task_from_micro_task_table(task_name)
    else:
        raise Exception("match for complete task not found: " + str(task))

def input_undo_complete_task(cmd, undo_complete_cmd, undo_complete_shortcut):
    task_name = remove_cmd_from_input(cmd, undo_complete_cmd, undo_complete_shortcut)
    print("task_name: "+str(task_name))
    script = """
                DELETE FROM completed_tasks
                WHERE name = ?
            """
    task = get_task(task_name, script)
    due = task["due"]
    #print("task: "+str(task))
    #task = get_completed_task(task_name)
    if task:
        delete_completed_task(task_name)
        script = """
            INSERT INTO tasks (
                name, due
            )
            VALUES (?, ?)
            """
        insert_two(task_name, due, script)
        #insert_task_table(task)
    else:
        raise Exception("match for undo task not found: "+str(cmd))