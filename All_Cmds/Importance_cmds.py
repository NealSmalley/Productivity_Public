from All_Cmds.Helper_cmds import remove_cmd_from_input
from Tables.Importance_Table import insert_importance, edit_importance_task


# def input_importance(cmd, importance_cmd, importance_shortcut):
#     if cmd.startswith(importance_cmd):
#         cmd = remove_cmd_from_input(cmd, importance_cmd, importance_shortcut)
#     elif cmd.startswith(importance_shortcut):
#         cmd = cmd.replace(importance_shortcut, "", 1).strip()
#     else:
#         raise Exception("invalid command")
#
#     if "," in cmd:
#         cmd_task_name, cmd_importance = [x.strip() for x in cmd.split(",")]
#         if cmd_importance.isdigit():
#             insert_importance(cmd_task_name, cmd_importance)
#         else:
#             raise Exception("importance must be a number")
#     else:
#         raise Exception("missing comma")

def input_edit_importance(cmd, edit_importance_cmd, edit_importance_shortcut):
    if cmd.startswith(edit_importance_cmd):
        cmd = remove_cmd_from_input(cmd, edit_importance_cmd, edit_importance_shortcut)
    elif cmd.startswith(edit_importance_shortcut):
        cmd = cmd.replace(edit_importance_shortcut, "", 1).strip()
    else:
        raise Exception("invalid command")

    if "," in cmd:
        cmd_task_name, cmd_importance = [x.strip() for x in cmd.split(",")]
        edit_importance_task(cmd_task_name, cmd_importance)
    else:
        raise Exception("missing comma")