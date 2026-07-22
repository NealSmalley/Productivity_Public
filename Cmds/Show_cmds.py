# from Cmds.Debug_cmds import debug_cmds
from Tables.Shared_Table_Functions import show_table


def input_show_table_cmd():
    print("show tables:")
    print("\t show task_table")
    print("\t show micro_table")
    print("\t show completed_table")
    print("\t show daily_table")
    print("\t show weekly_table")
    print("\t show monthly_table")
    print("\t show yearly_table")
    print("\t show once_table")
    print("\t show repeating_table")
    print("\t show school_table")
    print("\t show cur_date_table")
    print("\t show last_week_date_table")
    print("\t show backup_table")
    print("\t show location_table")
    print("\t show importance_table")

def input_show(cmd, show_cmd):
    table = cmd.replace(show_cmd, "")
    if table == "task_table":
        show_table("tasks")
    elif table == "micro_table":
        show_table("micro_tasks")
    elif table == "completed_table":
        show_table("completed_tasks")
    elif table == "daily_table":
        show_table("daily_tasks")
    elif table == "weekly_table":
        show_table("weekly_tasks")
    elif table == "monthly_table":
        show_table("monthly_tasks")
    elif table == "once_table":
        show_table("once_tasks")
    elif table == "repeating_table":
        show_table("repeating_tasks")
    elif table == "school_table":
        show_table("school_tasks")
    elif table == "cur_date_table":
        show_table("cur_date")
    elif table == "last_week_date_table":
        show_table("last_week")
    elif table == "backup_table":
        show_table("tasks_backup")
    elif table == "yearly_table":
        show_table("yearly_tasks")
    elif table == "location_table":
        show_table("task_locations")
    elif table == "events_table":
        show_table("events")
    elif table == "importance_table":
        show_table("importance_tasks")
    elif table == "food_table":
        show_table("food_tasks")
    elif table == "event_table":
        show_table("events")
    elif table == "completed_classes":
        show_table("completed_classes")
    else:
        print("Invalid Table: " +str(table))

def input_short_cmd():
    print("short cuts:")
    print("\t \"sh \" is shortcut")
    print("\t \"c \" is complete:")
    print("\t \"do \" is done:")
    print("\t \"uc\" is undo complete")
    print("\t \"n \" is new:")
    print("\t \"nm \" is new micro:")
    print("\t \"cn \" is custom new:")
    print("\t \"s \" is school:")
    print("\t \"d \" is delete:")
    print("\t \"w \" is wait:")
    print("\t \"ed \" is edit date:")
    print("\t \"r \" is rename:")
    print("\t \"ba \" is begin again:")
    print("\t \"h \" is help:")




