from All_Cmds.Delete_cmds import delete_repeating_type_task
from All_Cmds.Helper_cmds import remove_cmd_from_input
from All_Cmds.New_task_cmds import insert_to_specific_rep_table


def input_edit_repeating(cmd, edit_repeating_cmd, edit_repeating_shortcut):
    if cmd.startswith(edit_repeating_cmd):
        cmd = remove_cmd_from_input(cmd, edit_repeating_cmd, edit_repeating_shortcut)
    elif cmd.startswith(edit_repeating_shortcut):
        cmd = cmd.replace(edit_repeating_shortcut, "", 1).strip()
    else:
        raise Exception("invalid command")

    if "," in cmd:
        cmd_task_name, cmd_repeating = [x.strip() for x in cmd.split(",")]
        delete_repeating_type_task(cmd_task_name)
        insert_to_specific_rep_table(cmd_task_name, cmd_repeating)
    else:
        raise Exception("missing comma")