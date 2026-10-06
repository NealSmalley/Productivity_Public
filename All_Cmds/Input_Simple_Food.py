from All_Cmds.Helper_cmds import remove_cmd_from_input
from Tables.Food_Simplifier_Table import insert_simple_food
from Tables.Importance_Table import insert_importance


def input_simple_food(cmd, simple_food_cmd, simple_food_shortcut):
    if cmd.startswith(simple_food_cmd):
        cmd = remove_cmd_from_input(cmd, simple_food_cmd, simple_food_shortcut)
    elif cmd.startswith(simple_food_shortcut):
        cmd = cmd.replace(simple_food_shortcut, "", 1).strip()
    else:
        raise Exception("invalid command")

    insert_simple_food(cmd)
