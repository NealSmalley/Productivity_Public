# from All_Cmds.Debug_cmds import debug_cmds
from To_do_list.db.Tables.Food_Table import get_all_food
from To_do_list.db.Tables.Recipes_Table import get_all_recipes_and_ingredients
from To_do_list.db.Tables.Shared_Table_Functions import show_table
from To_do_list.utils.Helper_display import print_indented_list


def rules():
    print("""
    Rules:
        - make sure tasks are actionable
            - bad example: clean house is not actionable
            - good example: spray and wipe down toilet and sink is actionable
        - Do not use micro tasks for things that take more than 10mins
            - bad example: task: learn python, micro task: watch all python beginner videos
            - good example: task: groceries, micro task: apples, pears, oranges, etc
        - Have energy correspond to your peak energy hours
            - high energy: 10am - 2pm
            - medium energy: 2-3pm
            - low energy: 3pm+
        - Use the due date that you NEED it to get done and not the due date you WANT it to get done
            - For personal projects don't put that you want to finish it today put it in someday maybe
    """)

def show_missing_ingredients(cmd_recipes):
    missing_ing = []
    recipes = []
    recipes.extend(recipe.strip() for recipe in cmd_recipes.split(","))
    recipes_and_ingredients = get_all_recipes_and_ingredients()
    all_ingredients = list({
        ingredient.strip()
        for recipe_name in recipes
        if recipe_name in recipes_and_ingredients
        for ingredient in recipes_and_ingredients[recipe_name].split("+")
    })
    all_food = get_all_food()
    for ing in all_ingredients:
        match = False
        for food in all_food:
            if food in ing:
                match = True
        if match == False:
            print("missing ingredient: ", ing)
            missing_ing.append(ing)


def input_show_table_cmd():
    print("show tables:")
    show_options = [
        "task_table",
        "micro_table",
        "completed_table",
        "daily_table",
        "weekly_table",
        "monthly_table",
        "yearly_table",
        "once_table",
        "repeating_table",
        "school_table",
        "event_table",
        "cur_date_table",
        "last_week_date_table",
        "backup_table",
        "location_table",
        "importance_table",
        "recipes_table",
        "food_table",
        "start_time_table",
        "ordinal_occurrences_table",
        "rules",
        "location",
        "recipes ingredients: recipe1, recipe2, recipe3, exc..."
    ]
    print_indented_list(show_options, "show ", "")


def input_show(tbs):
    tables = {
        "task_table": "tasks",
        "micro_table": "micro_tasks",
        "completed_table": "completed_tasks",
        "daily_table": "daily_tasks",
        "weekly_table": "weekly_tasks",
        "monthly_table": "monthly_tasks",
        "yearly_table": "yearly_tasks",
        "once_table": "once_tasks",
        "repeating_table": "repeating_tasks",
        "school_table": "school_tasks",
        "event_table": "events",
        "cur_date_table": "cur_date",
        "last_week_date_table": "last_week",
        "backup_table": "tasks_backup",
        "location_table": "task_locations",
        "importance_table": "",
        "recipes_table": "importance_tasks",
        "food_table": "food_tasks",
        "ordinal_occurrences_table": "ordinal_occurrences",
        "completed_classes_table": "completed_classes",
        "recipes_table": "recipes",
        "consistency_table": "consistency_tasks",
        "specific_time_table": "specific_time_table",
        "notes_table": "notes",
        "ordinal_occurrences_table": "ordinal_occurrences",
        "rules_table": "",
        "manual_sorted_table": "manual_sorted_tasks",
        "last_scripture_table": "last_scripture_table",
        # "start_time_table",
    }
    for tb in tbs:
        for input,table_name in tables.items():
            print(f"input: {input}, tb: {tb}")
            if input == tb:
                print("running show_table")
                show_table(table_name)
                return
    raise Exception(f"Invalid Table: {tb}")

def input_short_cmd():
    print("short cuts:")
    short_cmds = [
        ("sh", "shortcut"),
        ("c", "complete"),
        ("do", "done"),
        ("uc", "undo complete"),
        ("n", "new"),
        ("nm", "new micro"),
        ("cn", "custom new"),
        ("s", "school"),
        ("d", "delete"),
        ("w", "wait"),
        ("ed", "edit date"),
        ("r", "rename"),
        ("ba", "begin again"),
        ("h", "help"),
    ]
    
    template = "\t \"shrtcut \" is standard"
    replace_words = ["shrtcut","standard"]
    print_indented_list(short_cmds, template, replace_words)
    print("\t \"h \" is help:")


def show_location(cmd, get_tasks_by_location, indented_rows):
    location = cmd["location"]
    location_rows = get_tasks_by_location(location)
    indented_rows(location_rows)