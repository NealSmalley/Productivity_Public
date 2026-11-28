from To_do_list.utils.Helper_cmds import remove_cmd_from_input
from To_do_list.utils.Helper_display import print_indented_list
from To_do_list.db.Tables.Completed_Table import delete_completed_task
from To_do_list.db.Tables.Consistency import delete_consistency_task
from To_do_list.db.Tables.Daily_Table import delete_daily_task
from To_do_list.db.Tables.Event_Table import delete_event
from To_do_list.db.Tables.Food_Table import delete_food_task
from To_do_list.db.Tables.Importance_Table import delete_important_task
from To_do_list.db.Tables.Location_Table import delete_location_task
from To_do_list.db.Tables.Manual_Sorted_Table import delete_manual_sorted_task
from To_do_list.db.Tables.Micro_Task_Table import delete_micro_task
from To_do_list.db.Tables.Monthly_Table import delete_monthly_task
from To_do_list.db.Tables.Notes_Table import delete_note_task
from To_do_list.db.Tables.Once_Table import delete_once_task
from To_do_list.db.Tables.Ordinal_Occurrence_Table import delete_ordinal_occurrence_task
from To_do_list.db.Tables.Repeating_Table import delete_repeating_task
from To_do_list.db.Tables.School_Table import delete_school_task
from To_do_list.db.Tables.Task_Table import delete_task_from_task_table
from To_do_list.db.Tables.Weekly_Table import delete_weekly_task


def input_delete_from_table_cmd():
    print("delete from tables:")
    options = [
        "task_table",
        "micro_table",
        "completed_table",
        "daily_table",
        "weekly_table",
        "monthly_table",
        "once_table",
        "repeating_table",
        "school_table"
    ]
    delete_options = []
    for option in options:
        delete_option_phrase = "delete "+str(option)+", task_name"
        delete_options.append(delete_option_phrase)
    print_indented_list(delete_options)

def input_delete_task(cmd, delete_cmd, delete_shortcut):
    task_name = remove_cmd_from_input(cmd, delete_cmd, delete_shortcut)
    delete_task(task_name)

def delete_task(task_name):
    delete_task_from_task_table(task_name)
    delete_micro_task(task_name)
    delete_completed_task(task_name)
    delete_repeating_task(task_name)
    delete_school_task(task_name)
    delete_food_task(task_name)
    delete_important_task(task_name)
    delete_consistency_task(task_name)
    delete_note_task(task_name)
    delete_location_task(task_name)
    delete_repeating_type_task(task_name)
    delete_manual_sorted_task(task_name)
    delete_event(task_name)



def delete_repeating_type_task(task_name):
    delete_once_task(task_name)
    delete_daily_task(task_name)
    delete_weekly_task(task_name)
    delete_monthly_task(task_name)
    delete_ordinal_occurrence_task(task_name)


def cmd_multi_delete_task(task_names):
    for task_name in task_names:
        task_name_strip = task_name.strip()
        print("task_name_strip: " + str(task_name_strip))
        delete_task(task_name_strip)