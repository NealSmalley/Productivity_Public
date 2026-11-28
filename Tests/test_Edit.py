from To_do_list.All_Cmds.Delete_cmds import delete_task
from To_do_list.Inputs import edit_options
from Tests.Input_helper import edit_two_param_normal, edit_two_param_normal_short

#python -m pytest -v Tests/test_Edit.py
def test_rename():
    cmd_type = "rename"
    name = "test_og_rename"
    second_param = "test_rename"
    edit_two_param_normal(cmd_type, name, second_param)

def test_r():
    cmd_shrt = "r"
    cmd_type = "rename"
    name = "test_og_rename"
    second_param = "test_rename"
    edit_two_param_normal_short(cmd_type, name, second_param, cmd_shrt)

def test_edit_date():
    cmd_type = "edit date"
    name = "test_edit_date_name"
    date = "Aug 22 by 10:00am"
    yr = "2026"
    delete_task(name)
    result = edit_options(cmd_type + ":" + name + ", " + date + ", " + yr)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    if result[2] != date:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + date)
    if result[3] != yr:
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected " + yr)
    print(f"result is {result}")

def test_ed():
    cmd_shrt = "ed"
    cmd_type = "edit date"
    name = "test_edit_date_name"
    date = "Aug 22 by 10:00am"
    yr = "2026"
    delete_task(name)
    result = edit_options(cmd_shrt + " " + name + ", " + date + ", " + yr)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    if result[2] != date:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + date)
    if result[3] != yr:
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected " + yr)
    print(f"result is {result}")


def test_edit_importance():
    cmd_type = "edit importance"
    name = "test_edit_importance_name"
    edit_importance = "8"
    edit_two_param_normal(cmd_type, name, edit_importance)

def test_edit_importance_shrt():
    cmd_shrt = "ei"
    cmd_type = "edit importance"
    name = "test_edit_importance_name"
    edit_importance = "8"
    edit_two_param_normal_short(cmd_type, name, edit_importance, cmd_shrt)

def test_edit_repeating():
    cmd_type = "edit repeating"
    name = "test_edit_repeating_name"
    edit_repeating = "once"
    edit_two_param_normal(cmd_type, name, edit_repeating)

def test_edit_repeating_shrt():
    cmd_shrt = "er"
    cmd_type = "edit repeating"
    name = "test_edit_repeating_name"
    edit_repeating = "once"
    edit_two_param_normal_short(cmd_type, name, edit_repeating, cmd_shrt)