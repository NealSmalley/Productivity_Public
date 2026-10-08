from All_Cmds.Cmds import execute_cmds
from All_Cmds.Complete_cmds import complete_individual_task
from All_Cmds.Delete_cmds import delete_task
from Character_Upgrade import complete_task
from Datetime_helper import get_yesterday
from Restart import restart_all_repeats
from Tables.Bom_last_scripture_table import set_last_scripture, drop_last_scripture_table, create_last_scripture_table
from Tables.Completed_Table import insert_completed_task
from Tables.Cur_Date_Table import replace_cur_date
from Tables.Event_Table import insert_event, show_event_table, delete_event, get_all_events
from Tables.Location_Table import insert_task_location
from Tables.Shared_Table_Functions import create_table


from All_Cmds.Input_cmds import missing_location_and_importance
from Restart import restart_all_repeats
from Tables.Importance_Table import insert_importance, show_important_table
from Tables.Shared_Table_Functions import create_table
from Display import display
from Inputs import get_input_with_timeout
from Tables.Task_Table import get_task_date_from_task_table, show_task_table, get_daily_not_completed_task_dates
import time
import threading

refresh_display = False

# def ignored_tasks():
#     #currently doesn't include cs324
#     #removed_list = removed_tasks()
#     #completed_list = completed_tasks()
#     #did_not_do_list = did_not_do()
#     return removed_list + completed_list + did_not_do_list


def create_tables():
    print("Create Tables")
    tables_list = [
        """
            CREATE TABLE IF NOT EXISTS websites (
                name TEXT,
                website TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS canvas_files (
                name TEXT,
                grade_file TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS learningsuite_files(
                name TEXT,
                what_if_file TEXT,
                assignments_file TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS tasks (
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS once_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS repeating_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS daily_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS weekly_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS monthly_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS yearly_tasks (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS ordinal_occurrences (
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS micro_tasks (
                micro_task_name TEXT,
                main_task_name TEXT,
                micro_task_date TEXT,
                micro_task_yr TEXT,
                UNIQUE(micro_task_name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS completed_tasks (
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS school_tasks (
                name TEXT,
                due TEXT,
                assignment_type TEXT,
                score TEXT,
                class_type TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS task_locations (
                name TEXT,
                location TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS events (
                name TEXT,
                date TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS notes (
                name TEXT,
                note TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS importance_tasks (
                name TEXT,
                importance TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS food_tasks (
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS cur_date (
                date TEXT
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS completed_classes (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS simple_foods (
                name TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS recipes (
                name TEXT,
                ingredients TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS consistency_tasks (
                name TEXT,
                count TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS specific_time_table (
                name TEXT,
                date TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS notes (
                name TEXT,
                note TEXT,
                UNIQUE(name)
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS cur_date (
                date TEXT
            )
        """,
        """
            CREATE TABLE IF NOT EXISTS tasks_backup(
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """,
    ]
    create_last_scripture_table()
    for table in tables_list:
        create_table(table)

def insert_event_loop():
    #"sunday school1",
    #"sunday school2",

    #,
    events = ["probable priority registration 45-84(juniors)(Fall)"]
    for event in events:
        date1 = get_task_date_from_task_table(event)
        insert_event(event, date1)

def set_daily_events_no_completed_to_completed():
    daily_not_completed = get_daily_not_completed_task_dates()
    events = get_all_events()

    for event in events:
        for daily in daily_not_completed:
            if daily["name"] == event["name"]:
                event_name = event["name"]
                event_date = event["date"]
                print(f"name: {event_name}")
                task = [event_name, event_date]
                insert_completed_task(task)


def main():
    timeout = 600#10min
    create_tables()
    restart_all_repeats()
    #insert_importance("Capture the live USGS GeoJSON feed twice and save both raw responses without overwriting either one.(M03 Curiosity Lab — Earthquakes: The Feed Is Not the Earth (old date: Sep 26 by 12:00am))","2")
    #insert_task_location("Weekly Study 04 (old date: Sep 26 by 12:00am)", "computer")
    #delete_task("Minimum Depth of Binary Tree: https://leetcode.com/problems/minimum-depth-of-binary-tree/description/")
    #practice importing deque
    while True:
        display()
        command = get_input_with_timeout(timeout)
        if command is None:
            restart_all_repeats()
            continue
        print("command:", command)
        execute_cmds(command,timeout)




if __name__ == "__main__":
    main()
