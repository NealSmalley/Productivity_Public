

def remove_cmd_from_input(cmd, cmd_start, shortcut_start):
    cmd = cmd.replace(cmd_start, "").strip()
    task_name = cmd.replace(shortcut_start, "", 1).strip()
    return task_name

def two_parameters_cmd(cmd):
    first_param = cmd.split(",")[0]
    second_param = cmd.split(",", 1)[1].strip()
    return first_param, second_param


def starts_with_cmds(cmd, std_cmd, short_cmd):
    return cmd.startswith(std_cmd) or cmd.startswith(short_cmd)