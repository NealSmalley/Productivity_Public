from All_Cmds.Helper_cmds import remove_cmd_from_input
from All_Cmds.New_task_cmds import inserting_new_task
from Tables.Food_Table import insert_food, get_food
from Tables.Importance_Table import insert_importance


def input_food(cmd, food_cmd, food_shortcut):
    if cmd.startswith(food_cmd):
        cmd = remove_cmd_from_input(cmd, food_cmd, food_shortcut)
    elif cmd.startswith(food_shortcut):
        cmd = cmd.replace(food_shortcut, "", 1).strip()
    else:
        raise Exception("invalid command")

    # if "," in cmd:
    #     cmd_task_name, cmd_task_date, cmd_task_yr = [x.strip() for x in cmd.split(",")]
    #     insert_food(cmd_task_name, cmd_task_date, cmd_task_yr)
    #     inserting_new_task("once", cmd_task_name, cmd_task_date, cmd_task_yr)
    #     insert_importance(cmd_task_name, "9")
    if get_food(cmd) is None:
        insert_food(cmd, "Dec 31 by 11:59pm", "9999")
    else:
        print("already in food table")
        #inserting_new_task("once", cmd_task_name, cmd_task_date, cmd_task_yr)
        #insert_importance(cmd_task_name, "9")