from To_do_list.Inputs import help_options

#python -m pytest -v Tests/test_Help.py

def test_help():
    cmd_type = "help"
    name = "test_help"
    result = help_options(cmd_type + ":" + name)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    print(f"result is {result}")

def test_h():
    cmd_shrt = "h"
    cmd_type = "help"
    name = "test_help"
    result = help_options(cmd_shrt + " " + name)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    print(f"result is {result}")


