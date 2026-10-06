from All_Cmds.Helper_cmds import remove_cmd_from_input
from Tables.Backend import insert_task_into_tasks
from Tables.Bom_last_scripture_table import get_last_scripture
from Tables.Completed_Table import delete_completed_task, get_task_from_completed_tasks
from Tables.Micro_Task_Table import delete_micro_task
from Tables.Shared_Table_Functions import get_task, insert_two
from Tables.Task_Table import delete_task_from_task_table


#from Create_list import get_list








    # has to do with consistency feature
    # all_consistency_tasks = get_all_consistency_tasks()
    # if task_name in [task.lower() for task in all_consistency_tasks]:
    #     print("task_name in all_consistency_tasks")
    #     consistency_task = get_consistency_task(task_name)
    #     print("consistency task: "+str(consistency_task))
    #     consistency_count = int(consistency_task["count"])
    #     consistency_count += 1
    #     print("consistency count: " + str(consistency_count))
    #     update_consistency_count(task_name, consistency_count)
    #     print("post update_consistency_count")
    #     progress_bar(consistency_count, 66, width=40)
    #     print("post progress bar")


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



