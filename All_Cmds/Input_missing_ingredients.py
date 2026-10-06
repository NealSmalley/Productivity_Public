from All_Cmds.Helper_cmds import remove_cmd_from_input
from Tables.Food_Table import get_all_food
from Tables.Recipes_Table import insert_recipe, get_all_recipes_and_ingredients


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

