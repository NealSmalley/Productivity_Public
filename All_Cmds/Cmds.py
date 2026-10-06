from All_Cmds.Complete_cmds import complete_individual_task
from All_Cmds.Delete_cmds import delete_repeating_type_task, input_delete_task, delete_task
from All_Cmds.Edit_task_cmds import input_rename_task, input_edit_date, find_and_edit_task
from All_Cmds.New_task_cmds import input_new_micro_task, inserting_new_task, \
    insert_to_specific_rep_table, input_school_task
from All_Cmds.Show_cmds import input_show, input_show_table_cmd
from All_Cmds.Rename import rename_task
from All_Cmds.Undo_complete import undo_complete_task
from CanvasAPI.canvas_token import get_canvas_courses
from Datetime_helper import date_to_datetime
from Help import input_help_cmd, input_descriptions_cmd, input_complete_cmds, input_delete_cmds, input_new_cmds, \
    input_edit_cmds, input_display_cmds, input_information_cmds, input_other_cmds, input_all_cmds
from Parser import school_task_parsers
from Tables.Bom_last_scripture_table import get_last_scripture
from Tables.Completed_Classes_Table import insert_completed_classes_table
from Create_list import get_list
from Tables.Completed_Table import insert_completed_task, edit_completed_task_name
from Tables.Consistency import input_new_habit, insert_consistency_task
from Tables.Cur_Date_Table import get_cur_year
from Tables.Event_Table import insert_event
from Tables.Food_Simplifier_Table import insert_simple_food
from Tables.Food_Table import get_food, insert_food, get_all_food
from Tables.Importance_Table import insert_importance, edit_importance_task, get_important_task
from Tables.Location_Table import add_location, insert_task_location, get_tasks_by_location, input_hide, \
    get_location_task
from Tables.Manual_Sorted_Table import drop_manual_sorted_table, get_manual_sorted_tasks, move_manual_sorted_task
from Tables.Micro_Task_Table import delete_micro_task, insert_micro_task_table, edit_micro_task_name
from Tables.Monthly_Table import edit_monthly_task_name
from Tables.Notes_Table import input_note, insert_note
from Tables.Once_Table import edit_once_task_name
from Tables.Recipes_Table import insert_recipe, input_recipes_ingredients, get_all_recipes_and_ingredients
from Tables.Repeating_Table import insert_repeating, edit_repeating_task_name
from Tables.School_Table import insert_school_table, edit_school_task_name
from Tables.Shared_Table_Functions import get_task, indented_rows
from Tables.Specific_Time_Table import insert_new_start_time
from Tables.Task_Table import delete_task_from_task_table, get_task_date_from_task_table, edit_task_name, get_all_tasks_names
from Tables.Weekly_Table import edit_weekly_task_name
from Tables.Daily_Table import edit_daily_task_name
from barcode_scanner import food_list_maker, food_simplifier
from All_Cmds.Debug_cmds import clear_screen, restart
from bom_daily_tasks import update_daily_scripture_task
from Inputs import get_input_with_timeout


def execute_complete(cmd):
    cmd_type = cmd[0]
    if cmd_type == "complete":
        task_name = cmd[1]
        complete_individual_task(task_name)
        if task_name == get_last_scripture():
            print("update_daily_scripture_task running")
            update_daily_scripture_task()
    elif cmd_type == "completed class":
        class_name = cmd[1]
        insert_completed_classes_table(class_name)
    elif cmd_type == "complete multi":
        task_names = cmd[1]
        cmd_multi_complete_task(task_names)
    elif cmd_type == "done":
        cmd_done_task()

def execute_new(cmd):
    cmd_type = cmd[0]
    if cmd_type == "new":
        rep, name, date, yr, importance, location = cmd[1:7]
        inserting_new_task(rep, name, date, yr)
        insert_importance(name, int(importance.strip()))
        insert_task_location(name, location)
    elif cmd_type == "new micro":
        rep, name, main_name, date, yr = cmd[1:6]
        inserting_new_task(rep, name, date, yr)

        importance_task = get_important_task(main_name)
        importance = importance_task["importance"]
        location_task = get_location_task(main_name)
        location = location_task["location"]
        print(f"importance: {importance}")
        print(f"location: {location}")
        insert_importance(name, int(importance.strip()))
        insert_task_location(name, location)

        insert_micro_task_table([name, main_name, date, yr])
    elif cmd_type == "new habit":
        input_new_habit(cmd)
        rep, name, date, yr = cmd[1:5]
        inserting_new_task(rep, name, date, yr)
        insert_consistency_task(name, "0")
    elif cmd_type == "new school":
        name, due, assignment_type, score, weight, class_type = cmd[1:7]
        due_datetime = date_to_datetime(due, get_cur_year())
        insert_school_table([name, due_datetime, assignment_type, score, weight, class_type])
    elif cmd_type == "new food":
        name = cmd[1]
        if get_food(name) is None:
            insert_food(name, "Dec 31 by 11:59pm", "9999")
        else:
            print("already in food table")
    elif cmd_type == "new note":
        name, note = cmd[1:3]
        insert_note(name, note)
    elif cmd_type == "new start time":
        name, date, yr = cmd[1:4]
        dt = date_to_datetime(date, yr)
        insert_new_start_time([name, dt])
    elif cmd_type == "new location":
        name, location = cmd[1:3]
        insert_task_location(name, location)
    elif cmd_type == "new event":
        name = cmd[1]
        date = get_task_date_from_task_table(name)
        insert_event(name, date)
    elif cmd_type == "new importance":
        name, importance = cmd[1:3]
        if importance.isdigit():
            insert_importance(name, importance)
        else:
            raise Exception("importance must be a number")
    elif cmd_type == "new simple food":
        name = cmd[1]
        insert_simple_food(name)
    elif cmd_type == "new recipe":
        name, ingredients = cmd[1:3]
        insert_recipe(name, ingredients)
    elif cmd_type == "new ordinal occurrence":
        print("new ordinal occurrence is under construction")


def execute_show(cmd):
    cmd_type = cmd[0]
    if cmd_type == "show":
        name = cmd[1]
        input_show(name)
    elif cmd_type == "show recipes ingredients":
        print("show recipes ingredients is under construction")
        # input_recipes_ingredients(cmd, "recipes ingredients:", cmd_std_shrt["recipes ingredients:"])
    elif cmd_type == "show location":
        location = cmd[1]
        location_rows = get_tasks_by_location(location)
        indented_rows(location_rows)
    elif cmd_type == "show missing ingredients":
        # input_missing_ingredients(cmd, "missing ingredients:", cmd_std_shrt["missing ingredients:"])
        missing_ing = []
        recipes = []
        if "," in cmd:
            for recipe_name in cmd.split(","):
                recipes.append(recipe_name.strip())
        else:
            recipes.append(cmd.strip())

        recipes_and_ingredients = get_all_recipes_and_ingredients()
        all_ingredients = list({
            ingredient.strip()
            for recipe_name in recipes
            if recipe_name in recipes_and_ingredients
            for ingredient in recipes_and_ingredients[recipe_name].split("+")
        })
        all_food = get_all_food()
        for ing in all_ingredients:
            match = 0
            for food in all_food:
                if food in ing:
                    match = 1
            if match == 0:
                print("missing ingredient: ", ing)
                missing_ing.append(ing)



def execute_cmds(cmd, timeout):
    cmd_type = cmd[0]
    if cmd_type.startswith("complete") or cmd_type.startswith("done"):
        execute_complete(cmd)
    elif cmd_type.startswith("new"):
        execute_new(cmd)
    elif cmd_type.startswith("edit") or cmd_type.startswith("rename"):
        if cmd_type == "rename":
            name, new_name = cmd[1:3]
            rename_task(name, new_name)
        elif cmd_type == "edit date":
            name, date, yr = cmd[1:4]
            dt = str(date_to_datetime(date, yr))
            find_and_edit_task(name, dt)
        elif cmd_type == "edit importance":
            name, importance = cmd[1:3]
            edit_importance_task(name, importance)
        elif cmd_type == "edit repeating":
            name, repeating = cmd[1:3]
            delete_repeating_type_task(name)
            insert_to_specific_rep_table(name, repeating)


    elif cmd_type.startswith("delete"):

        if cmd_type == "delete":
            name = cmd[1]
            delete_task(name)
        elif cmd_type == "delete multi":
            task_names = cmd[1]
            cmd_multi_delete_task(task_names)

    elif cmd_type.startswith("show"):
        execute_show(cmd)
    elif cmd_type.startswith("undo"):
        if cmd_type == "undo complete":
            name = cmd[1]
            undo_complete_task(name)
    elif cmd_type.startswith("help"):
        if cmd_type == "help" and len(cmd) == 1:
            print("other basic commands:")
            cmd_list = [
                "help: descriptions",
                "help: show",
                "help: complete",
                "help: delete",
                "help: new",
                "help: edit",
                "help: display",
                "help: information",
                "help: other",
                "help: all"
            ]
            for cmd in cmd_list:
                print("\t " + str(cmd))
        else:
            help_type = cmd[1]
            if help_type == "show":
                input_show_table_cmd()
            elif help_type == "descriptions":
                input_descriptions_cmd()
            elif help_type == "complete":
                input_complete_cmds()
            elif help_type == "delete":
                input_delete_cmds()
            elif help_type == "new":
                input_new_cmds()
            elif help_type == "edit":
                input_edit_cmds()
            elif help_type == "display":
                input_display_cmds()
            elif help_type == "information":
                input_information_cmds()
            elif help_type == "other":
                input_other_cmds()
            elif help_type == "all":
                input_all_cmds()
            else:
                raise Exception("unknown command: " + cmd)
        cmd = get_input_with_timeout(timeout)
        print("cmd: "+str(cmd))
        execute_cmds(cmd,timeout)
    elif cmd_type.startswith("update"):
        if cmd_type == "update barcodes":
            food_list = food_list_maker()
            food_simplifier(food_list)
        elif cmd_type == "update school":
            school_task_parsers()
            get_canvas_courses()
        elif cmd_type == "update manual sort":
            drop_manual_sorted_table()
    elif cmd_type.startswith("begin_again") or cmd_type.startswith("clear") or cmd_type.startswith("restart") or cmd_type.startswith("hide") or cmd_type.startswith("before"):
        if cmd_type == "begin_again":
            print("begin again needs to be rebuilt")
        elif cmd_type == "clear":
            clear_screen()
        elif cmd_type == "restart":
            restart()
        elif cmd_type == "hide location":
            #display_list_with_hidden_tasks = input_hide(cmd, "hide:", cmd_std_shrt["hide:"])
            location = cmd[1]
            location_specific_display_list = []
            all_tasks_at_location = get_tasks_by_location(location)
            all_tasks = get_all_tasks_names()
            for task in all_tasks:
                if task not in all_tasks_at_location:
                    location_specific_display_list.append(task)
            #manual_input_refresh_list(display_list_with_hidden_tasks)
            print("hide location is still under construction")
        elif cmd_type == "before":
            name = cmd[1]
            position_task = cmd[2]
            sorted_tasks = get_manual_sorted_tasks()
            sort_order = get_sort_position(sorted_tasks, position_task)
            print(f"sort order is {sort_order}")
            move_manual_sorted_task(name, sort_order)
            sorted_tasks1 = get_manual_sorted_tasks()
            print("sorted tasks:")
            for task in sorted_tasks1:
                print("\t " + str(task))

def get_sort_position(sorted_tasks, position_task):
    for task in sorted_tasks:
        if position_task.lower() == task["name"].lower():
            return task["sort_order"]
    raise Exception("sort position not found. position_task: " + str(position_task))

def cmd_multi_complete_task(task_names):
    for task_name in task_names.split(","):
        task_name_strip = task_name.strip()
        complete_individual_task(task_name_strip)

def cmd_multi_delete_task(task_names):
    for task_name in task_names.split(","):
        task_name_strip = task_name.strip()
        print("task_name_strip: " + str(task_name_strip))
        delete_task(task_name_strip)

def cmd_done_task():
    display_list = get_list()
    next_task = display_list.pop()
    name, due = next_task[1:3]
    insert_completed_task([name, due])
    delete_task_from_task_table(name)
    delete_micro_task(name)



    #Should I include this as a cmd?
    # elif cmd == "wait":
    #     input_waiting_for(cmd, "wait:", cmd_std_shrt["wait:"])
    # elif cmd == "backup":
        # create_backup_table()
        # input_commands(display_list)
    # elif cmd == "edit date location":
    # for location_task in location_tasks:
    #     task_name = location_task[0]
    #     print("task_name:", task_name)
    #     find_and_edit_task(task_name, datetime_str_date)
    # location_date = remove_cmd_from_input(cmd, "edit date location:", cmd_std_shrt["edit date location:"])
    # location, date = two_parameters_cmd(location_date)
    # datetime_str_date = input_date_to_datetime_str(date)
    # location_tasks = get_tasks_by_location(location)




#not sure where these came from
#missing_location_and_importance()
                #missing_location_and_importance()
                #input_commands(display_list)

