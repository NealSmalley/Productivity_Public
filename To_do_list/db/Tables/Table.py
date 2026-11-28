from To_do_list.db.Tables.Backup_Database import create_backup_table
from To_do_list.db.Tables.Bom_last_scripture_table import create_last_scripture_table
from To_do_list.db.Tables.Completed_Classes_Table import create_completed_classes_table
from To_do_list.db.Tables.Completed_Table import create_completed_table
from To_do_list.db.Tables.Cur_Date_Table import create_cur_date_table
from To_do_list.db.Tables.Daily_Table import create_daily_table
from To_do_list.db.Tables.Event_Table import create_events_table
from To_do_list.db.Tables.Food_Simplifier_Table import create_food_simplifier_table
from To_do_list.db.Tables.Food_Table import create_food_table
from To_do_list.db.Tables.Importance_Table import create_importance_table
from To_do_list.db.Tables.Location_Table import create_location_table
from To_do_list.db.Tables.Micro_Task_Table import create_micro_task_table
from To_do_list.db.Tables.Monthly_Table import create_monthly_table
from To_do_list.db.Tables.Notes_Table import create_notes_table
from To_do_list.db.Tables.Once_Table import create_once_table
from To_do_list.db.Tables.Ordinal_Occurrence_Table import create_ordinal_ocurrence_table
from To_do_list.db.Tables.Recipes_Table import create_recipes_table
from To_do_list.db.Tables.Repeating_Table import create_repeating_table
from To_do_list.db.Tables.Specific_Time_Table import create_specific_time_table
from To_do_list.db.Tables.Task_Table import create_task_table
from To_do_list.db.Tables.Task_Times_Table import create_task_times_table
from To_do_list.db.Tables.Weekly_Table import create_weekly_table
from To_do_list.db.Tables.Year_Table import create_yearly_table


def create_task_state_tables():
    create_task_table()
    create_completed_table()
    create_once_table()
    create_repeating_table() #change this to have the task name and which repeating table the task goes to

def create_time_based_tables():
    create_daily_table()
    create_weekly_table()
    create_monthly_table()
    create_yearly_table()
    create_ordinal_ocurrence_table()
    create_cur_date_table()
    create_specific_time_table()

def create_task_helper_tables():
    create_micro_task_table()
    create_notes_table()
    create_location_table()
    create_events_table()
    create_importance_table()

def create_food_tables():
    create_food_table()
    create_food_simplifier_table()
    create_recipes_table()

def create_other_tables():
    create_completed_classes_table()
    create_backup_table()
    create_last_scripture_table()

def create_tables():
    print("Create Tables")
    create_task_state_tables()
    create_time_based_tables()
    create_task_helper_tables()
    create_food_tables()
    create_other_tables()
    create_task_times_table()

    
    