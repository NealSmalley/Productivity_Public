from Cmds.Helper_cmds import remove_cmd_from_input
from Cmds.New_task_cmds import inserting_new_task
from Tables.Food_Table import insert_food


def input_food(cmd, food_cmd, food_shortcut):
    if cmd.startswith(food_cmd):
        cmd = remove_cmd_from_input(cmd, food_cmd, food_shortcut)
    elif cmd.startswith(food_shortcut):
        cmd = cmd.replace(food_shortcut, "", 1).strip()
    else:
        raise Exception("invalid command")

    if "," in cmd:
        cmd_task_name, cmd_task_date, cmd_task_yr = [x.strip() for x in cmd.split(",")]
        insert_food(cmd_task_name, cmd_task_date, cmd_task_yr)
        inserting_new_task("once", cmd_task_name, cmd_task_date, cmd_task_yr)
    else:
        raise Exception("missing comma")