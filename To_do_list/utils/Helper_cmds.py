

def remove_cmd_from_input(cmd, cmd_start, shortcut_start):
    if cmd_start in cmd:
        cmd = cmd.replace(cmd_start, "").strip()
        return cmd
    elif shortcut_start in cmd:
        cmd = cmd.replace(shortcut_start, "", 1).strip()
        return cmd
    else:
        raise Exception(f"Something was wrong with cmd {cmd}, cmd_start: {cmd_start}, shortcut_start: {shortcut_start}")


def two_parameters_cmd(cmd):
    first_param = cmd.split(",")[0]
    second_param = cmd.split(",", 1)[1].strip()
    return first_param, second_param


def starts_with_either_cmd(cmd, std_cmd, short_cmd):
    if cmd.startswith(std_cmd) or cmd.startswith(short_cmd):
        return cmd.startswith(std_cmd) or cmd.startswith(short_cmd)
    else:
        return False

def starts_with_cmds(cmd, std_cmd, short_cmd):
    reps = get_rep_dict()
    short_cmd_with_space = short_cmd.strip() + " "
    cmds = [std_cmd, short_cmd_with_space]
    for std, shrt in reps.items():
        new_shrt = short_cmd + shrt + " "
        cmds.append(new_shrt)
    for each_cmd in cmds:
        if cmd.startswith(each_cmd):
            return True
    return False



def get_rep_dict():
        rep_dict = {
            "once": "o",
            "daily": "d",
            "weekly": "w",
            "monthly": "m",
            "yearly": "y",
            # #monday
            # "first monday" : "firstm",
            # "second monday" : "sm",
            # "third monday" : "tm",
            # "fourth monday" : "fourthm",
            # "fifth monday" : "fifthm",
            # #tuesday
            # "first tuesday": "firsttu",
            # "second tuesday": "stu",
            # "third tuesday": "ttu",
            # "fourth tuesday": "fourthtu",
            # "fifth tuesday": "fifthtu",
            # #wednesday
            # "first wednesday": "firstw",
            # "second wednesday": "sw",
            # "third wednesday" : "tw",
            # "fourth wednesday" : "fourthw",
            # "fifth wednesday": "fifthw",
            # #thursday
            # "first thursday": "firstth",
            # "second thursday": "sth",
            # "third thursday": "tth",
            # "fourth thursday": "fourthth",
            # "fifth thursday": "fifthth",
            # #friday
            # "first friday": "firstfri",
            # "second friday" : "sfri",
            # "third friday": "tfri",
            # "fourth friday" : "fourthfri",
            # "fifth friday" : "fifthfri",
            # #saturday
            # "first saturday": "firstsat",
            # "second saturday": "ssat",
            # "third saturday": "tsat",
            # "fourth saturday": "fourthsat",
            # "fifth saturday": "fifthsat",
            # #sunday
            # "first sunday": "firstsun",
            # "second sunday": "ssun",
            # "third sunday": "tsun",
            # "fourth sunday": "fourthsun",
            # "fifth sunday": "fifthsun",
        }
        return rep_dict


