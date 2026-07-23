from Cmds.Helper_cmds import remove_cmd_from_input
from Tables.Completed_Table import delete_completed_task
from Tables.Daily_Table import delete_daily_task
from Tables.Food_Table import delete_food_task
from Tables.Importance_Table import delete_important_task
from Tables.Micro_Task_Table import delete_micro_task
from Tables.Monthly_Table import delete_monthly_task
from Tables.Once_Table import delete_once_task
from Tables.Repeating_Table import delete_repeating_task
from Tables.School_Table import delete_school_task
from Tables.Task_Table import delete_task_from_task_table
from Tables.Weekly_Table import delete_weekly_task


def input_delete_from_table_cmd():
    print("delete from tables:")
    print("\t delete task_table, task_name")
    print("\t delete micro_table, task_name")
    print("\t delete completed_table, task_name")
    print("\t delete daily_table, task_name")
    print("\t delete weekly_table, task_name")
    print("\t delete monthly_table, task_name")
    print("\t delete once_table, task_name")
    print("\t delete repeating_table, task_name")
    print("\t delete school_table, task_name")

def input_delete_task(cmd, delete_cmd, delete_shortcut):
    task_name = remove_cmd_from_input(cmd, delete_cmd, delete_shortcut)
    delete_task(task_name)

def delete_task(task_name):
    delete_task_from_task_table(task_name)
    delete_micro_task(task_name)
    delete_completed_task(task_name)
    delete_daily_task(task_name)
    delete_weekly_task(task_name)
    delete_monthly_task(task_name)
    delete_once_task(task_name)
    delete_repeating_task(task_name)
    delete_school_task(task_name)
    delete_food_task(task_name)
    delete_important_task(task_name)
