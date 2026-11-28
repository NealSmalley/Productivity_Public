from To_do_list.All_Cmds.Delete_cmds import delete_task
from Tests.Input_helper import show_one_param_normal, show_one_param_short
from To_do_list.Inputs import show_options

#python -m pytest -v Tests/test_Show.py

def test_show():
    cmd_type = "show"
    name = "test_show_name"
    show_one_param_normal(cmd_type, name)

def test_s():
    cmd_shrt = "s"
    cmd_type = "show"
    name = "test_show_name"
    show_one_param_short(cmd_type, name, cmd_shrt)

def test_show_location():
    cmd_type = "show location"
    name = "test_show_location"
    show_one_param_normal(cmd_type, name)

def test_sl():
    cmd_shrt = "sl"
    cmd_type = "show location"
    name = "test_show_location_name"
    show_one_param_short(cmd_type, name, cmd_shrt)

def test_show_recipe_ingredients():
    cmd_type = "show recipes ingredients"
    input1 = "fried rice"
    input2 = "chicken pot pasta"
    result = show_options(cmd_type + ":" + input1 + ", " + input2)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != input1:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + input1)
    if result[2] != input2:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + input2)
    print(f"result is {result}")

def test_sri():
    cmd_shrt = "sri"
    cmd_type = "show recipes ingredients"
    input1 = "fried rice"
    input2 = "chicken pot pasta"
    result = show_options(cmd_shrt + " " + input1 + ", " + input2)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != input1:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + input1)
    if result[2] != input2:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + input2)
    print(f"result is {result}")


def test_show_missing_ingredients():
    cmd_type = "show missing ingredients"
    input1 = "fried rice"
    input2 = "chicken pot pasta"
    result = show_options(cmd_type + ":" + input1 + ", " + input2)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != input1:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + input1)
    if result[2] != input2:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + input2)
    print(f"result is {result}")

def test_smi():
    cmd_shrt = "smi"
    cmd_type = "show missing ingredients"
    input1 = "fried rice"
    input2 = "chicken pot pasta"
    result = show_options(cmd_shrt + " " + input1 + ", " + input2)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != input1:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + input1)
    if result[2] != input2:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + input2)
    print(f"result is {result}")