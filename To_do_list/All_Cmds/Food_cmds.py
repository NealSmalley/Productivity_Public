from To_do_list.utils.Helper_cmds import remove_cmd_from_input
from To_do_list.All_Cmds.New_task_cmds import inserting_new_task
from To_do_list.db.Tables.Food_Simplifier_Table import insert_simple_food
from To_do_list.db.Tables.Food_Table import get_all_food, insert_food, get_food
from To_do_list.db.Tables.Importance_Table import insert_importance
from To_do_list.db.Tables.Recipes_Table import get_all_recipes_and_ingredients, insert_recipe


def input_simple_food(cmd, simple_food_cmd, simple_food_shortcut):
    if cmd.startswith(simple_food_cmd):
        cmd = remove_cmd_from_input(cmd, simple_food_cmd, simple_food_shortcut)
    elif cmd.startswith(simple_food_shortcut):
        cmd = cmd.replace(simple_food_shortcut, "", 1).strip()
    else:
        raise Exception("invalid command")

    insert_simple_food(cmd)

def input_food(cmd, food_cmd, food_shortcut):
    if cmd.startswith(food_cmd):
        cmd = remove_cmd_from_input(cmd, food_cmd, food_shortcut)
    elif cmd.startswith(food_shortcut):
        cmd = cmd.replace(food_shortcut, "", 1).strip()
    else:
        raise Exception("invalid command")

    if get_food(cmd) is None:
        insert_food(cmd, "Dec 31 by 11:59pm", "9999")
    else:
        print("already in food table")

def input_add_recipe(cmd, add_recipe_cmd, add_recipe_shortcut):
    if cmd.startswith(add_recipe_cmd):
        cmd = remove_cmd_from_input(cmd, add_recipe_cmd, add_recipe_shortcut)
    elif cmd.startswith(add_recipe_shortcut):
        cmd = cmd.replace(add_recipe_shortcut, "", 1).strip()
    else:
        raise Exception("invalid command")

    if "," in cmd:
        recipe_name, ingredients = [x.strip() for x in cmd.split(",")]
        insert_recipe(recipe_name, ingredients)
    else:
        raise Exception("missing comma")


def input_missing_ingredients(cmd, missing_ingredients_cmd, missing_ingredients_shortcut):
    if cmd.startswith(missing_ingredients_cmd):
        cmd = remove_cmd_from_input(cmd, missing_ingredients_cmd, missing_ingredients_shortcut)
    elif cmd.startswith(missing_ingredients_shortcut):
        cmd = cmd.replace(missing_ingredients_shortcut, "", 1).strip()
    else:
        raise Exception("invalid command")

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
    # print(f"all food: {all_food}")
    # print(f"ingredients: {all_ingredients}")
    for ing in all_ingredients:
        match = 0
        for food in all_food:
            if food in ing:
                match = 1
        if match == 0:
            print("missing ingredient: ", ing)
            missing_ing.append(ing)