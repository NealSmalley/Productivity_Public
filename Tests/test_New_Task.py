import pytest

from Cmds.Delete_cmds import delete_task
from Cmds.New_task_cmds import inserting_new_task, input_new_task
from Tables.Micro_Task_Table import insert_micro_task_table, get_micro_task
from Tables.Repeating_Table import get_rep_task
from Tables.Task_Table import get_task_from_task_table


# def test_all_new_task():
#     test_inserting_task_into_task_table()
#     test_inserting_task_into_rep_table()
#     test_bad_input_cmd_for_input_new_task()
#     test_normal_input_cmd_for_input_new_task()
#     test_shortcut_input_cmd_for_input_new_task()
#     test_no_rep_shortcut_input_cmd_for_input_new_task()
#     test_bad_rep_shortcut_input_cmd_for_input_new_task()
#     test_missing_comma_shortcut_input_cmd_for_input_new_task()
#     test_too_many_commas_shortcut_input_cmd_for_input_new_task()
#     test_missing_comma_normal_input_cmd_for_input_new_task()
#     test_too_many_commas_normal_input_cmd_for_input_new_task()

#inserting_new_task()

def test_inserting_task_into_task_table():
    task_name = "test_create_new_task"
    try:
        inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
        task = get_task_from_task_table(task_name)
        assert task is not None, "Task wasn't inserted into task table"
    finally:
        delete_task(task_name)

def test_inserting_task_into_rep_table():
    inserting_new_task("once", "test_create_new_task", "Dec 31 by 11:59pm", "9999")
    rep_task = get_rep_task("test_create_new_task")
    assert rep_task is not None, "Task wasn't inserted into repeating table"
    delete_task("test_create_new_task")

#input_new_task() - normal

def test_bad_input_cmd_for_input_new_task():
    with pytest.raises(Exception):
        input_new_task("z")

def test_normal_input_cmd_for_input_new_task():
    input_new_task("new: once, test_create_new_task, Dec 31 by 11:59pm, 9999")
    task = get_task_from_task_table("test_create_new_task")
    assert task is not None, "new normal task wasn't inserted into task table"
    delete_task("test_create_new_task")

def test_no_rep_for_normal_input_new_task():
    with pytest.raises(Exception):
        input_new_task("new: , test_create_new_task, Dec 31 by 11:59pm")

def test_wrong_rep_for_normal_input_new_task():
    with pytest.raises(Exception):
        input_new_task("new: wrong, test_create_new_task, Dec 31 by 11:59pm")

def test_missing_comma_normal_input_cmd_for_input_new_task():
    with pytest.raises(Exception):
        input_new_task("new: once test_create_new_task, Dec 31 by 11:59pm")

def test_too_many_commas_normal_input_cmd_for_input_new_task():
    with pytest.raises(Exception):
        input_new_task("new: once, test_create_new_task, Dec 31 by 11:59pm, 9999, 9999")



#input_new_task() - shortcut

def test_shortcut_input_cmd_for_input_new_task():
    input_new_task("no test_create_new_task, Dec 31 by 11:59pm, 9999")
    task = get_task_from_task_table("test_create_new_task")
    assert task is not None, "new shortcut task wasn't inserted into task table"
    delete_task("test_create_new_task")

def test_no_rep_shortcut_input_cmd_for_input_new_task():
    with pytest.raises(Exception):
        input_new_task("n test_create_new_task, Dec 31 by 11:59pm, 9999")

def test_bad_rep_shortcut_input_cmd_for_input_new_task():
    with pytest.raises(Exception):
        input_new_task("nZ test_create_new_task, Dec 31 by 11:59pm, 9999")

def test_missing_comma_shortcut_input_cmd_for_input_new_task():
    with pytest.raises(Exception):
        input_new_task("n test_create_new_task, Dec 31 by 11:59pm")

def test_too_many_commas_shortcut_input_cmd_for_input_new_task():
    with pytest.raises(Exception):
        input_new_task("n test_create_new_task, Dec 31 by 11:59pm, 9999, 9999")

#micro tasks

def test_insert_micro_task_table():
    task = ["test_micro_name","test_main_name", "Dec 31 by 11:59pm", "9999"]
    insert_micro_task_table(task)
    micro_task = get_micro_task("test_micro_name")
    assert micro_task is not None
    delete_task("test_micro_name")

