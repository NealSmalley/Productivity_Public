from To_do_list.Inputs import display_options
#python -m pytest -v Tests/test_Display.py

def test_begin_again():
    cmd_type = "begin again"
    result = display_options(cmd_type)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")

def test_ba():
    cmd_shrt = "ba"
    cmd_type = "begin again"
    result = display_options(cmd_shrt)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")


def test_clear():
    cmd_type = "clear"
    result = display_options(cmd_type)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")

def test_cl():
    cmd_shrt = "cl"
    cmd_type = "clear"
    result = display_options(cmd_shrt)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")

def test_restart():
    cmd_type = "restart"
    result = display_options(cmd_type)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")

def test_res():
    cmd_shrt = "res"
    cmd_type = "restart"
    result = display_options(cmd_shrt)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")

def test_hide():
    cmd_type = "hide"
    result = display_options(cmd_type)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")

def test_hi():
    cmd_shrt = "hi"
    cmd_type = "hide"
    result = display_options(cmd_shrt)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")