from To_do_list.Inputs import undo_options


#python -m pytest -v Tests/test_Undo.py


def test_undo_complete():
    cmd_type = "undo complete"
    name = "test_undo_complete"
    result = undo_options(cmd_type + ":" + name)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    print(f"result is {result}")

def test_uc():
    cmd_shrt = "uc"
    cmd_type = "undo complete"
    name = "test_undo_complete"
    result = undo_options(cmd_shrt + " " + name)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    print(f"result is {result}")