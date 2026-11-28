from To_do_list.All_Cmds.Delete_cmds import delete_task
from To_do_list.Inputs import new_options, complete_options, edit_options, delete_options, show_options


def new_two_param_short(cmd_type, name, second_param, cmd_shrt):
    delete_task(name)
    result = new_options(cmd_shrt + " " + name + ", " + second_param)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    if result[2] != second_param:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + second_param)
    print(f"result is {result}")

def new_two_param_normal(cmd_type, name, second_param):
    delete_task(name)
    result = new_options(cmd_type + ":" + name + ", " + second_param)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    if result[2] != second_param:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + second_param)
    print(f"result is {result}")

def new_one_param_normal(cmd_type, name):
    delete_task(name)
    result = new_options(cmd_type + ":" + name)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    print(f"result is {result}")

def new_one_param_short(cmd_type, name, cmd_shrt):
    delete_task(name)
    result = new_options(cmd_shrt + " " + name)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    print(f"result is {result}")

def complete_one_param_normal(cmd_type, name):
    result = complete_options(cmd_type + ":" + name)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    print(f"result is {result}")

def complete_one_param_short(cmd_type, name, cmd_shrt):
    result = complete_options(cmd_shrt + " " + name)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    print(f"result is {result}")

def edit_two_param_normal(cmd_type, name, second_param):
    delete_task(name)
    result = edit_options(cmd_type + ":" + name + ", " + second_param)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    if result[2] != second_param:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + second_param)
    print(f"result is {result}")

def edit_two_param_normal_short(cmd_type, name, second_param, cmd_shrt):
    delete_task(name)
    result = edit_options(cmd_shrt + " " + name + ", " + second_param)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    if result[2] != second_param:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + second_param)
    print(f"result is {result}")

def delete_one_param_normal(cmd_type, name):
    delete_task(name)
    result = delete_options(cmd_type + ":" + name)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    print(f"result is {result}")

def show_one_param_normal(cmd_type, name):
    result = show_options(cmd_type + ":" + name)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    print(f"result is {result}")

def show_one_param_short(cmd_type, name, cmd_shrt):
    result = show_options(cmd_shrt + " " + name)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    print(f"result is {result}")