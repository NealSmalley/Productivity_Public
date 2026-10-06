from Tables.Completed_Table import edit_completed_task_name
from Tables.Importance_Table import edit_importance_task, edit_importance_task_name
from Tables.Micro_Task_Table import edit_micro_task_name
from Tables.Monthly_Table import edit_monthly_task_name
from Tables.Once_Table import edit_once_task_name
from Tables.Repeating_Table import edit_repeating_task_name
from Tables.School_Table import edit_school_task_name
from Tables.Shared_Table_Functions import get_task
from Tables.Task_Table import edit_task_name
from Tables.Weekly_Table import edit_weekly_task_name
from Tables.Daily_Table import edit_daily_task_name


def rename_task(name, new_name):
    script = "SELECT * FROM tasks WHERE name = ?"
    received_task = get_task(name, script)
    if received_task:
        edit_task_name(name, new_name)
        edit_micro_task_name(name, new_name)
        edit_completed_task_name(name, new_name)
        edit_daily_task_name(name, new_name)
        edit_weekly_task_name(name, new_name)
        edit_monthly_task_name(name, new_name)
        edit_once_task_name(name, new_name)
        edit_repeating_task_name(name, new_name)
        edit_school_task_name(name, new_name)
        edit_importance_task_name(name, new_name)
    else:
        raise Exception("Task not found")