from Cmds.Complete_cmds import input_complete_task, input_done_task, input_undo_complete_task, input_multi_complete_task
from Cmds.Completed_Classes_cmds import input_completed_classes_cmds
from Cmds.Delete_cmds import input_delete_task
from Cmds.Food_cmds import input_food
from Cmds.Helper_cmds import starts_with_cmds, remove_cmd_from_input, two_parameters_cmd
from Cmds.Importance_cmds import input_importance
from Cmds.New_task_cmds import input_new_task, input_new_micro_task, input_school_task
from Cmds.Edit_task_cmds import input_waiting_for, input_edit_date, input_rename_task, find_and_edit_task
from Cmds.Show_cmds import input_short_cmd, input_show, input_show_table_cmd
from Datetime_helper import input_date_to_datetime_str
from Debug import reset_yesterday_date
from Cmds.Debug_cmds import clear_screen
from Tables.Backup_Database import create_backup_table
from Cmds.Info_cmds import rules
from Cmds.Debug_cmds import restart
from Tables.Event_Table import add_event
from Tables.Location_Table import get_tasks_by_location, add_location
from Tables.Shared_Table_Functions import indented_rows
from turso_http import fetch_all


def input_instructions():
    print("complete: task_name")
    print("new: task_type, task_name, Jan 12 by 11:59pm, 2026")
    print("help")

def input_help_cmd():
    print("other basic commands:")
    cmd_list = [
        "done",
        "undo complete: task_name",
        "multi complete: task_name1, task_name2, task_name3",
        "delete: task_name",
        "new micro: task_rep, micro_task_name, main_task_name, micro_task_date, micro_task_yr",
        "school: task_name, due_date, assignment_type, score, weight, class_type",
        "wait: task_name, minutes",
        "edit_date: task_name, Jan 12 by 11:59pm",
        "rename: task_name, new_task_name",
        "begin again",
        "shortcut",
        "rules",
        "clear",
        "restart",
        "add location: task_name, location",
        "location: location",
        "edit date location: location, edit date",
        "add event: event_name, date",
        "importance: task_name, importance",
        "completed class: class_name"
    ]
    for cmd in cmd_list:
        print("\t " + str(cmd))
    input_show_table_cmd()
    #debug_cmds()



def input_commands(display_list):
    cmd = input("Input: ")

    cmd_std_shrt = {
        "complete:" : "c ",
        "multi complete:" : "mc ",
        "done" : "do ",
        "undo complete:" : "uc ",
        "new:" : "n",
        "school:" : "s ",
        "delete:" : "d ",
        "wait:" : "w ",
        "edit date:" : "ed ",
        "begin again" : "ba ",
        "help" : "h ",
        "rename:" : "r ",
        "new micro:" : "nm ",
        "shortcut" : "sh ",
        "reset yesterday" : "ry ",
        "rules" : "ru ",
        "backup" : "bu ",
        "clear" : "cl ",
        "restart" : "re ",
        "yearly:" : "y ",
        "add location:" : "al ",
        "location:" : "l ",
        "edit date location:": "edl ",
        "add event:" : "ae ",
        "show ": "shw ",
        "food:" : "f ",
        "important:" : "i ",
        "completed class:" : "cc "
    }

    #debug cmds
    try:
        if cmd[0] == " ":
            cmd = cmd[1:]
        if starts_with_cmds(cmd, "complete:", cmd_std_shrt["complete:"]):
            input_complete_task(cmd, "complete:", cmd_std_shrt["complete:"])
        elif starts_with_cmds(cmd, "completed class:", cmd_std_shrt["completed class:"]):
            input_completed_classes_cmds(cmd, "completed class:", cmd_std_shrt["completed class:"])
        elif starts_with_cmds(cmd, "multi complete:", cmd_std_shrt["multi complete:"]):
            input_multi_complete_task(cmd, "multi complete:", cmd_std_shrt["multi complete:"])
        elif starts_with_cmds(cmd, "done", cmd_std_shrt["complete:"]):
            input_done_task(display_list)
        elif starts_with_cmds(cmd, "undo complete:", cmd_std_shrt["undo complete:"]):
            input_undo_complete_task(cmd, "undo complete:", cmd_std_shrt["undo complete:"])
        elif starts_with_cmds(cmd, "new micro:", cmd_std_shrt["new micro:"]):
            input_new_micro_task(cmd, "new micro:", cmd_std_shrt["new micro:"])
        elif starts_with_cmds(cmd, "new:", cmd_std_shrt["new:"]):
            input_new_task(cmd)
            missing_location_and_importance()
        elif starts_with_cmds(cmd, "school:", cmd_std_shrt["school:"]):
            input_school_task(cmd, "school:", cmd_std_shrt["school:"])
        elif starts_with_cmds(cmd, "delete:", cmd_std_shrt["delete:"]):
            input_delete_task(cmd, "delete:", cmd_std_shrt["delete:"])
        elif starts_with_cmds(cmd, "wait:", cmd_std_shrt["wait:"]):
            input_waiting_for(cmd, "wait:", cmd_std_shrt["wait:"])
        elif starts_with_cmds(cmd, "edit date:", cmd_std_shrt["edit date:"]):
            input_edit_date(cmd, "edit date:", cmd_std_shrt["edit date:"])
        elif starts_with_cmds(cmd, "rename:", cmd_std_shrt["rename:"]):
            input_rename_task(cmd, "rename:", cmd_std_shrt["rename:"])
        elif starts_with_cmds(cmd, "food:", cmd_std_shrt["food:"]):
            input_food(cmd, "food:", cmd_std_shrt["food:"])
        elif starts_with_cmds(cmd, "help", cmd_std_shrt["help"]):
            input_help_cmd()
            input_commands(display_list)
        elif starts_with_cmds(cmd, "shortcut", cmd_std_shrt["shortcut"]):
            input_short_cmd()
            input_commands(display_list)
        elif starts_with_cmds(cmd, "backup", cmd_std_shrt["backup"]):
            create_backup_table()
            input_commands(display_list)
        elif starts_with_cmds(cmd, "begin again", cmd_std_shrt["begin again"]):
            pass
        elif starts_with_cmds(cmd, "show ", cmd_std_shrt["show "]):
            input_show(cmd, "show ")
            input_commands(display_list)
        elif starts_with_cmds(cmd, "reset yesterday", cmd_std_shrt["reset yesterday"]):
            reset_yesterday_date()
        elif starts_with_cmds(cmd, "rules", cmd_std_shrt["rules"]):
            rules()
            input_commands(display_list)
        elif starts_with_cmds(cmd, "clear", cmd_std_shrt["clear"]):
            clear_screen()
            input_commands(display_list)
        elif starts_with_cmds(cmd, "restart", cmd_std_shrt["restart"]):
            restart()
        elif starts_with_cmds(cmd, "add location:", cmd_std_shrt["add location:"]):
            add_location(cmd, "add location:", cmd_std_shrt["add location:"])
            input_commands(display_list)
        elif starts_with_cmds(cmd, "add event:", cmd_std_shrt["add event:"]):
            add_event(cmd, "add event:", cmd_std_shrt["add event:"])
        elif starts_with_cmds(cmd, "location:", cmd_std_shrt["location:"]):
            location = remove_cmd_from_input(cmd, "location:", cmd_std_shrt["location:"])
            location_rows = get_tasks_by_location(location)
            indented_rows(location_rows)
            input_commands(display_list)
        elif starts_with_cmds(cmd, "edit date location:", cmd_std_shrt["edit date location:"]):
            location_date = remove_cmd_from_input(cmd, "edit date location:", cmd_std_shrt["edit date location:"])
            location, date = two_parameters_cmd(location_date)
            datetime_str_date = input_date_to_datetime_str(date)
            location_tasks = get_tasks_by_location(location)
            for location_task in location_tasks:
                task_name = location_task[0]
                print("task_name:",task_name)
                find_and_edit_task(task_name, datetime_str_date)
        elif starts_with_cmds(cmd, "important:", cmd_std_shrt["important:"]):
            input_importance(cmd, "important:", cmd_std_shrt["important:"])
        else:
            print("command not recognized")
            input_commands(display_list)

    except Exception as e:
        print("Invalid Command:",e)
        input_commands(display_list)

def missing_location_and_importance():
        print("missing_location_and_importance")
        missing_locations, missing_importance = get_missing_task_information()
        if missing_locations:
            print("Add locations to the following tasks:")
            for missing_location in missing_locations:
                print(f"\t {missing_location}")
        if missing_importance:
            print("Add importance to the following tasks:")
            for missing in missing_importance:
                print(f"\t {missing}")
        empty_display_list = []
        input_commands(empty_display_list)

def get_missing_task_information():
    rows = fetch_all("""
        SELECT
            t.name,
            CASE
                WHEN tl.name IS NULL AND e.name IS NULL
                THEN 1
                ELSE 0
            END AS missing_location,
            CASE
                WHEN it.name IS NULL
                 AND e.name IS NULL
                 AND m.micro_task_name IS NULL
                THEN 1
                ELSE 0
            END AS missing_importance
        FROM tasks t
        LEFT JOIN task_locations tl
            ON t.name = tl.name
        LEFT JOIN importance_tasks it
            ON t.name = it.name
        LEFT JOIN events e
            ON t.name = e.name
        LEFT JOIN micro_tasks m
            ON t.name = m.micro_task_name
        WHERE
            (tl.name IS NULL AND e.name IS NULL)
            OR
            (
                it.name IS NULL
                AND e.name IS NULL
                AND m.micro_task_name IS NULL
            )
    """)

    missing_locations = []
    missing_importance = []

    for row in rows:
        if row["missing_location"] == 1:
            missing_locations.append(row["name"])

        if row["missing_importance"] == 1:
            missing_importance.append(row["name"])

    return missing_locations, missing_importance















