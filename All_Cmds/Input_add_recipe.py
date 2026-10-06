from All_Cmds.Helper_cmds import remove_cmd_from_input
from Tables.Recipes_Table import insert_recipe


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