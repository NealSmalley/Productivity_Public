from To_do_list.Inputs import update_options

#python -m pytest -v Tests/test_Update.py

def test_update_barcodes():
    cmd_type = "update barcodes"
    result = update_options(cmd_type)
    print(f"result: {result}")
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")

def test_ub():
    cmd_shrt = "ub"
    cmd_type = "update barcodes"
    result = update_options(cmd_shrt)
    print(f"result is {result}")
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)



def test_update_school():
    cmd_type = "update school"
    result = update_options(cmd_type)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")


def test_usc():
    cmd_shrt = "usc"
    cmd_type = "update school"
    result = update_options(cmd_shrt)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")
