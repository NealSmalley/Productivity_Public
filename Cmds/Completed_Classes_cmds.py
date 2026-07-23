from Cmds.Helper_cmds import remove_cmd_from_input
from Tables.Completed_Classes_Table import insert_completed_classes_table


def input_completed_classes_cmds(cmd, completed_classes_cmd, completed_classes_shortcut):
    if cmd.startswith(completed_classes_cmd):
        cmd = remove_cmd_from_input(cmd, completed_classes_cmd, completed_classes_shortcut)
    elif cmd.startswith(completed_classes_shortcut):
        cmd = cmd.replace(completed_classes_shortcut, "", 1).strip()
    else:
        raise Exception("invalid command")
    insert_completed_classes_table(cmd)