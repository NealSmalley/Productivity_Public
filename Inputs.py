from ctypes import c_short
from datetime import timedelta
import select
import sys

from All_Cmds.Complete_cmds import complete_individual_task
from All_Cmds.Helper_cmds import starts_with_these_two_cmds, remove_cmd_from_input, starts_with_cmds, get_rep_dict
from Datetime_helper import get_now
from Tables.Cur_Date_Table import get_cur_year


#normal and shortcut cmds
def get_new_cmd_and_shortcuts():
    new_cmd_std_shrt = {
        "new:": "n",
        "new school:": "nsc",
        "new micro:": "nmi",
        "new location:": "nl",
        "new event:": "nev",
        "new food:": "nf",
        "new simple food:": "nsf",
        "new importance:": "ni",
        "new recipe:": "nr",
        "new habit:": "nh",
        "new start time:": "nst",
        "new note:": "nn",
        "new ordinal occurrence:": "noc",
    }
    return new_cmd_std_shrt

def get_complete_cmd_and_shortcuts():
    complete_cmd_std_shrt = {
        "complete:": "c ",
        "complete multi:": "cm ",
        "done": "do ",
        "completed class:": "cc ",
    }
    return complete_cmd_std_shrt

def get_edit_cmd_and_shortcuts():
    edit_cmd_std_shrt = {
        "rename:": "r ",
        "edit date:": "ed ",
        "edit repeating:": "er ",
        "edit importance:": "ei ",
        "edit date location:": "edl ",
    }
    return edit_cmd_std_shrt

def get_show_cmd_and_shortcuts():
    show_cmd_std_shrt = {
        #0param
        #"show: rules": "sr ",
        #1param
        "show:": "s ",
        "show location:": "sl ",
        #infparam
        "show missing ingredients:": "smi ",
        "show recipes ingredients:": "sri ",
    }
    return show_cmd_std_shrt

def get_update_cmd_and_shortcuts():
    update_cmd_std_shrt = {
        "update barcodes": "ub",
        "update school": "usc",
        "update manual sort" : "ums"
    }
    return update_cmd_std_shrt

def get_display_cmd_and_shortcuts():
    display_cmd_std_shrt = {
        "begin again": "ba",
        "clear": "cl",
        "restart": "res",
        "hide:": "hi",
        "before:": "be"
    }
    return display_cmd_std_shrt

def get_undo_cmd_and_shortcuts():
    undo_cmd_std_shrt = {
        "undo complete:": "uc ",
    }
    return undo_cmd_std_shrt

def get_delete_cmd_and_shortcuts():
    delete_cmd_std_shrt = {
        "delete:": "d ",
        "delete multi:" : "dm "
    }
    return delete_cmd_std_shrt

def get_help_cmd_and_shortcuts():
    help_cmd_std_shrt = {
        "help:": "h ",
    }
    return help_cmd_std_shrt

def get_cmd_and_shortcuts():
    cmd_std_shrt = {
        #"wait:": "w ",
        #"shortcut": "sh ",
        #"reset yesterday": "ry ",
        "backup": "bu ",
        #"yearly:": "y ",
    }
    return cmd_std_shrt

# interprets input categories
def complete_options(cmd):
    cmd_std_shrt = get_complete_cmd_and_shortcuts()
    complete = "complete:"
    completed_class = "completed class:"
    complete_multi = "complete multi:"
    done = "done"

    c_shrt_cmd = cmd_std_shrt[complete]
    c_class_shrt_cmd = cmd_std_shrt[completed_class]
    c_multi_shrt_cmd = cmd_std_shrt[complete_multi]
    if starts_with_these_two_cmds(cmd, complete, c_shrt_cmd):
        task_name = remove_cmd_from_input(cmd, complete, c_shrt_cmd)
        return [complete.replace(":",""), task_name]
    elif starts_with_these_two_cmds(cmd, completed_class, c_class_shrt_cmd):
        task_names = remove_cmd_from_input(cmd, completed_class, c_class_shrt_cmd)
        return [completed_class.replace(":",""), task_names]
    elif starts_with_these_two_cmds(cmd, complete_multi, c_multi_shrt_cmd):
        task_name = remove_cmd_from_input(cmd, complete_multi, c_multi_shrt_cmd)
        return [complete_multi.replace(":", ""), task_name]
    elif cmd == done:
        return [done]
    else:
        raise Exception(f"Not a valid complete command: {cmd}")

def new_options(cmd):
    normal_and_shrt = get_new_cmd_and_shortcuts()
    new = "new:"
    n = normal_and_shrt[new]
    new_micro = "new micro:"
    nmi = normal_and_shrt[new_micro]
    new_habit = "new habit:"
    nh = normal_and_shrt[new_habit]
    new_school = "new school:"
    ns = normal_and_shrt[new_school]
    new_food = "new food:"
    nf = normal_and_shrt[new_food]
    new_note = "new note:"
    nn = normal_and_shrt[new_note]
    new_start_time = "new start time:"
    nst = normal_and_shrt[new_start_time]
    new_location = "new location:"
    nl = normal_and_shrt[new_location]
    new_event = "new event:"
    ne = normal_and_shrt[new_event]
    new_importance = "new importance:"
    ni = normal_and_shrt[new_importance]
    new_simple_food = "new simple food:"
    nsf = normal_and_shrt[new_simple_food]
    new_recipe = "new recipe:"
    nr = normal_and_shrt[new_recipe]
    new_ordinal_occurrence = "new ordinal occurrence:"
    noo = normal_and_shrt[new_ordinal_occurrence]



    #1 param
    if starts_with_these_two_cmds(cmd, new_event, ne):
        return one_param(cmd, new_event, ne)
    elif starts_with_these_two_cmds(cmd, new_food, nf):
        return one_param(cmd, new_food, nf)
    elif starts_with_these_two_cmds(cmd, new_simple_food, nsf):
        return one_param(cmd, new_simple_food, nsf)
    elif starts_with_these_two_cmds(cmd, new_habit, nh):
        return one_param(cmd, new_habit, nh)
    #2 param
    elif starts_with_these_two_cmds(cmd, new_note, nn):
        return two_param(cmd, new_note, nn)
    elif starts_with_these_two_cmds(cmd, new_location, nl):
        return two_param(cmd, new_location, nl)
    elif starts_with_these_two_cmds(cmd, new_importance, ni):
        return two_param(cmd, new_importance, ni)

    elif starts_with_cmds(cmd, new, n):
        cmd_type = new.replace(":", "")
        cmd = remove_cmd_from_input(cmd, new, n)
        rep, cmd = cmd_repetition(cmd)
        name, cmd = cmd_task_name(cmd)
        date, yr, cmd = cmd_date_yr(cmd)
        importance, location = cmd.split(",", 1)
        importance = importance.strip()
        location = location.strip()
        return [cmd_type, rep, name, date, yr, importance, location]
    elif starts_with_cmds(cmd, new_micro, nmi):
        cmd_type = new_micro.replace(":", "")
        cmd = remove_cmd_from_input(cmd, new_micro, nmi)
        rep, cmd = cmd_repetition(cmd)
        micro_name, cmd = cmd_task_name(cmd)
        main_name, cmd = cmd_task_name(cmd)
        print(f"cmd1: {cmd}")
        date, yr, cmd = cmd_date_yr(cmd)
        print(f"cmd2: {cmd}")
        return [cmd_type, rep, micro_name, main_name, date, yr]

    elif starts_with_these_two_cmds(cmd, new_school, ns):
        cmd_type = new_school.replace(":", "")
        school_params = remove_cmd_from_input(cmd, new_school, ns)
        name, due, assignment_type, score, weight, class_type = [x.strip() for x in school_params.split(",")]
        return [cmd_type, name, due, assignment_type, score, weight, class_type]

    elif starts_with_these_two_cmds(cmd, new_start_time, nst):
        cmd_type = new_start_time.replace(":", "")
        cmd = remove_cmd_from_input(cmd, new_start_time, nst)
        name, cmd = cmd_task_name(cmd)
        date, yr, cmd = cmd_date_yr(cmd)
        return [cmd_type, name, date, yr]

    elif starts_with_these_two_cmds(cmd, new_recipe, nr):
        cmd_type = new_recipe.replace(":", "")
        cmd = remove_cmd_from_input(cmd, new_recipe, nr)
        name, cmd = cmd_task_name(cmd)
        ingredients = cmd
        return [cmd_type, name, ingredients]

    elif starts_with_these_two_cmds(cmd, new_ordinal_occurrence, noo):
        cmd_type = new_ordinal_occurrence.replace(":", "")
        cmd = remove_cmd_from_input(cmd, new_ordinal_occurrence, noo)
        raise Exception("new ordinal occurrence is still under construction")
    else:
        raise Exception(f"new command {cmd} not recognized")

def edit_options(cmd):
    cmd_std_shrt = get_edit_cmd_and_shortcuts()
    rename = "rename:"
    r = cmd_std_shrt[rename]
    edit_date = "edit date:"
    ed = cmd_std_shrt[edit_date]
    edit_importance = "edit importance:"
    ei = cmd_std_shrt[edit_importance]
    edit_repeating = "edit repeating:"
    er = cmd_std_shrt[edit_repeating]

    #2 params
    if starts_with_these_two_cmds(cmd, rename, r):
        return two_param(cmd, rename, r)
    elif starts_with_these_two_cmds(cmd, edit_importance, ei):
        return two_param(cmd, edit_importance, ei)
    elif starts_with_these_two_cmds(cmd, edit_repeating, er):
        return two_param(cmd, edit_repeating, er)
    #3 params
    elif starts_with_these_two_cmds(cmd, edit_date, ed):
        cmd_type = edit_date.replace(":", "")
        cmd = remove_cmd_from_input(cmd, edit_date, ed)
        name, cmd = cmd_task_name(cmd)
        date, yr, cmd = cmd_date_yr(cmd)
        return [cmd_type, name, date, yr]

def delete_options(cmd):
    cmd_std_shrt = get_delete_cmd_and_shortcuts()
    delete = "delete:"
    delete_multi = "delete multi:"
    d = cmd_std_shrt[delete]
    d_multi_shrt_cmd = cmd_std_shrt[delete_multi]

    if starts_with_these_two_cmds(cmd, delete, d):
        return one_param(cmd, delete, d)
    elif starts_with_these_two_cmds(cmd, delete_multi, d_multi_shrt_cmd):
        task_name = remove_cmd_from_input(cmd, delete_multi, d_multi_shrt_cmd)
        return [delete_multi.replace(":", ""), task_name]

def show_options(cmd):
    cmd_std_shrt = get_show_cmd_and_shortcuts()
    show = "show:"
    s = cmd_std_shrt[show]
    show_location = "show location:"
    sl = cmd_std_shrt[show_location]
    show_recipes_ingredients = "show recipes ingredients:"
    sri = cmd_std_shrt[show_recipes_ingredients]
    show_missing_ingredients = "show missing ingredients:"
    smi = cmd_std_shrt[show_missing_ingredients]
    #inf params
    if starts_with_these_two_cmds(cmd, show_recipes_ingredients, sri):
        cmd_type = show_recipes_ingredients.replace(":", "")
        cmd = remove_cmd_from_input(cmd, show_recipes_ingredients, sri)
        recipes = [recipe.strip() for recipe in cmd.split(",")]
        return [cmd_type] + recipes
    elif starts_with_these_two_cmds(cmd, show_missing_ingredients, smi):
        cmd_type = show_missing_ingredients.replace(":", "")
        cmd = remove_cmd_from_input(cmd, show_missing_ingredients, smi)
        recipes = [recipe.strip() for recipe in cmd.split(",")]
        return [cmd_type] + recipes
#one param
    elif starts_with_these_two_cmds(cmd, show_location, sl):
        return one_param(cmd, show_location, sl)
    elif starts_with_these_two_cmds(cmd, show, s):
        print(f"command: {cmd}, s_td_cmd: {show}, s_shrt_cmd: {s}")
        return one_param(cmd, show, s)

def undo_options(cmd):
    cmd_std_shrt = get_undo_cmd_and_shortcuts()
    undo_complete = "undo complete:"
    uc = cmd_std_shrt[undo_complete]
    if starts_with_these_two_cmds(cmd, undo_complete, uc):
        cmd_type = undo_complete.replace(":", "")
        undo_complete_task = remove_cmd_from_input(cmd, undo_complete, uc).strip()
        return [cmd_type, undo_complete_task]
    else:
        raise Exception("undo complete cmd not found")

def help_options(cmd):
    cmd_std_shrt = get_help_cmd_and_shortcuts()
    help = "help"
    h_std_cmd = "help:"
    h_shrt_cmd = cmd_std_shrt[h_std_cmd]

    if cmd == help:
        return [help]
    elif starts_with_these_two_cmds(cmd, h_std_cmd, h_shrt_cmd):
        return one_param(cmd, h_std_cmd, h_shrt_cmd)

def update_options(cmd):
    cmd_std_shrt = get_update_cmd_and_shortcuts()
    update_barcodes = "update barcodes"
    ub = cmd_std_shrt[update_barcodes]
    update_school = "update school"
    usc = cmd_std_shrt[update_school]
    update_manual_sort = "update manual sort"
    ums = cmd_std_shrt[update_manual_sort]

    if starts_with_these_two_cmds(cmd, update_barcodes, ub):
        return [update_barcodes]
    elif starts_with_these_two_cmds(cmd, update_school, usc):
        return [update_school]
    elif starts_with_these_two_cmds(cmd, update_manual_sort, ums):
        return [update_manual_sort]

    else:
        raise Exception(f"update cmd is not recognized {cmd}")

def display_options(cmd):
    cmd_std_shrt = get_display_cmd_and_shortcuts()
    begin_again = "begin again"
    ba = cmd_std_shrt[begin_again]
    clear = "clear"
    cl = cmd_std_shrt[clear]
    restart = "restart"
    res = cmd_std_shrt[restart]
    hide = "hide:"
    h = cmd_std_shrt[hide]
    before = "before:"
    be = cmd_std_shrt[before]

    if starts_with_these_two_cmds(cmd, begin_again, ba):
        return [begin_again]
    elif starts_with_these_two_cmds(cmd, clear, cl):
        return [clear]
    elif starts_with_these_two_cmds(cmd, restart, res):
        return [restart]
    elif starts_with_these_two_cmds(cmd, hide, h):
        return [hide]
    elif starts_with_these_two_cmds(cmd, before, be):
        return two_param(cmd, before, be)
    else:
        raise Exception(f"display cmd is not recognized {cmd}")

#input
def get_input_with_timeout(timeout):
        print("start of timeout")
        ready, _, _ = select.select([sys.stdin], [], [], timeout)
        print("end of timeout")
        if ready:
            cmd = input("Input: ")
        else:
            return None
        cmd_std_shrt_display = get_display_cmd_and_shortcuts()
        cmd_std_shrt = get_cmd_and_shortcuts()
        if cmd[0] == " ":
            cmd = cmd[1:]
        #complete
        elif starts_with_these_two_cmds(cmd, "complete", "c") or cmd.startswith("done"):
            return complete_options(cmd)

        #new
        elif starts_with_these_two_cmds(cmd, "new", "n"):
            return new_options(cmd)
        #edit
        elif starts_with_these_two_cmds(cmd, "edit", "e") or starts_with_these_two_cmds(cmd, "rename", "r "):
            return edit_options(cmd)
        #delete
        elif starts_with_these_two_cmds(cmd, "delete", "d"):
            return delete_options(cmd)
        #show
        elif starts_with_these_two_cmds(cmd, "show", "s"):
            return show_options(cmd)
        #update
        elif starts_with_these_two_cmds(cmd, "update", "up"):
            return update_options(cmd)
        #undo
        elif starts_with_these_two_cmds(cmd, "undo", "un"):
            return undo_options(cmd)
        #display
        elif starts_with_these_two_cmds(cmd, "begin again", cmd_std_shrt_display["begin again"]) or starts_with_these_two_cmds(cmd, "clear", cmd_std_shrt_display["clear"]) or starts_with_these_two_cmds(cmd, "restart", cmd_std_shrt_display["restart"]) or starts_with_these_two_cmds(cmd, "hide", cmd_std_shrt_display["hide:"]) or starts_with_these_two_cmds(cmd, "before", cmd_std_shrt_display["before:"]):
            return display_options(cmd)
        elif starts_with_these_two_cmds(cmd, "help", "h "):
            return help_options(cmd)
        else:
            print("command not recognized: " + str(cmd))
            get_input_with_timeout(timeout)



def cmd_repetition(cmd):
    reps = get_rep_dict()

    for std,shrt in reps.items():
        if cmd.startswith(std) or cmd.startswith(shrt):
            cmd = delete_cmd_repetition(cmd)
            return std, cmd
    raise Exception("Repetition not found: "+str(cmd))

def delete_cmd_repetition(cmd):
    reps = get_rep_dict()

    for std, shrt in reps.items():
        if cmd.startswith(std):
            return cmd.replace(std, "", 1).lstrip(", ")
        elif cmd.startswith(shrt):
            return cmd.replace(shrt, "", 1).lstrip(", ")
    raise Exception("Repetition not found inorder to delete: "+str(cmd))

def cmd_task_name(cmd):
    name = cmd.split(",", 1)[0]
    return name, cmd.replace(name, "").lstrip(", ")

def cmd_date_yr(cmd):
    now = get_now()
    yr = get_cur_year()
    if cmd.startswith("today"):
        date = now.replace(hour=23, minute=59)
        cmd = cmd.split(",", 1)[1]
        return date, yr, cmd
    elif cmd.startswith("tomorrow"):
        tomorrow = now + timedelta(days=1)
        date = tomorrow.replace(hour=23, minute=59)
        cmd = cmd.split(",", 1)[1]
        return date, yr, cmd
    elif cmd.startswith("someday maybe"):
        date = "Dec 31 by 11:59pm"
        yr = "9999"
        cmd = cmd.split(",", 1)[1]
        return date, yr, cmd
    elif any(char.isdigit() for char in cmd.split(",")[0]):
        parts = cmd.split(",", 2)
        date = parts[0]
        yr = parts[1]
        cmd = parts[2] if len(parts) > 2 else ""
        return date.strip(), yr.strip(), cmd
    raise Exception("date, yr and date_shortcut not found: "+str(cmd))



def one_param(cmd, std_cmd, shrt_cmd):
    cmd_type = std_cmd.replace(":", "")
    name = remove_cmd_from_input(cmd, std_cmd, shrt_cmd)
    return [cmd_type, name]

def two_param(cmd, std_cmd, shrt_cmd):
    cmd_type = std_cmd.replace(":", "")
    params = remove_cmd_from_input(cmd, std_cmd, shrt_cmd)
    name, second_param = [x.strip() for x in params.split(",")]
    return [cmd_type, name, second_param]

