import pytest

from To_do_list.All_Cmds.Complete_cmds import complete_individual_task
from To_do_list.All_Cmds.Delete_cmds import delete_task
from To_do_list.All_Cmds.New_task_cmds import inserting_new_task
from To_do_list.Inputs import complete_options
from To_do_list.db.Tables.Completed_Table import get_task_from_completed_tasks
from To_do_list.db.Tables.Task_Table import get_task_from_task_table
from Tests.Input_helper import new_one_param_normal, complete_one_param_normal, complete_one_param_short


#run this in terminal to run all tests
#python -m pytest -v Tests/test_Complete.py

def test_complete():
    cmd_type = "complete"
    name = "test_complete"
    complete_one_param_normal(cmd_type, name)

def test_c():
    cmd_type = "complete"
    name = "test_complete"
    cmd_shrt = "c"
    complete_one_param_short(cmd_type, name, cmd_shrt)

def test_complete_class():
    cmd_type = "completed class"
    name = "test_complete_class"
    complete_one_param_normal(cmd_type, name)

def test_cc():
    cmd_type = "completed class"
    name = "test_complete_class"
    cmd_shrt = "cc"
    complete_one_param_short(cmd_type, name, cmd_shrt)

def test_complete_multi():
    cmd_type = "complete multi"
    name = "complete_task1, complete_task2, complete_task3"
    complete_one_param_normal(cmd_type, name)

def test_cm():
    cmd_type = "complete multi"
    name = "test_complete"
    cmd_shrt = "cm"
    complete_one_param_short(cmd_type, name, cmd_shrt)

def test_done():
    cmd_type = "done"
    result = complete_options(cmd_type)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    print(f"result is {result}")


# #complete_individual_task()
# def test_complete_task_into_completed_table():
#     inserting_new_task("once", "test_completed_task", "Dec 31 by 11:59pm", "9999")
#     complete_individual_task("test_completed_task")
#     task = get_task_from_completed_tasks("test_completed_task")
#     assert task is not None, "Task wasn't inserted into completed table"
#     delete_task("test_completed_task")
#
# def test_complete_task_not_in_tasks_table():
#     task_name = "test_completed_task"
#     try:
#         inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
#         complete_individual_task(task_name)
#         with pytest.raises(Exception):
#             get_task_from_task_table(task_name)
#     finally:
#         delete_task(task_name)
#
# def test_wrong_task_for_completed_task():
#     try:
#         with pytest.raises(Exception):
#             inserting_new_task("once", "test_completed_task", "Dec 31 by 11:59pm", "9999")
#             complete_individual_task("test_wrong_task")
#     finally:
#         delete_task("test_completed_task")
#
# #input_completed_task()
# def test_input_completed_task():
#     inserting_new_task("once", "test_completed_task", "Dec 31 by 11:59pm", "9999")
#     input_complete_task("complete: test_completed_task", "complete:", "c ")
#     task = get_task_from_completed_tasks("test_completed_task")
#     assert task is not None, "Task from input_complete_task wasn't inserted into completed table"
#     delete_task("test_completed_task")
#
# def test_bad_cmd_input_completed_task():
#     try:
#         with pytest.raises(Exception):
#             inserting_new_task("once", "test_completed_task", "Dec 31 by 11:59pm", "9999")
#             input_complete_task("bad cmd: test_completed_task", "complete:", "c ")
#     finally:
#         delete_task("test_completed_task")
#
# def test_wrong_task_input_completed_task():
#     try:
#         with pytest.raises(Exception):
#             inserting_new_task("once", "test_completed_task", "Dec 31 by 11:59pm", "9999")
#             input_complete_task("complete: non_existent_task", "complete:", "c ")
#     finally:
#         delete_task("test_completed_task")
#
# #done
# def test_done():
#     task_name = "test_done_task"
#     delete_task(task_name)
#     inserting_new_task("once", task_name, "Aug 16 by 6:00pm", "2026")
#     task = get_task_from_task_table(task_name)
#     print("task:"+str(task))
#     display_list = ["once", task_name, "2026-08-16 06:00:00-06:00"]
#     input_done_task(display_list)
#     completed_task = get_task_from_completed_tasks(task_name)
#     print("completed_task:"+str(completed_task))
#     #assert completed_task is not None
#
#
#
# #input_multi_complete_task()
# def test_input_two_normal_multiple_completed_tasks():
#     task_name1 = "test_multi_completed_task1"
#     task_name2 = "test_multi_completed_task2"
#     inserting_new_task("once", task_name1, "Dec 31 by 11:59pm", "9999")
#     inserting_new_task("once", task_name2, "Dec 31 by 11:59pm", "9999")
#     input_multi_complete_task("multi complete: "+task_name1+" ,"+task_name2,"multi complete:","mc ")
#     task1 = get_task_from_completed_tasks(task_name1)
#     task2 = get_task_from_completed_tasks(task_name2)
#     assert task1 is not None, "Task1 wasn't inserted into completed table"
#     assert task2 is not None, "Task2 wasn't inserted into completed table"
#     delete_task(task_name1)
#     delete_task(task_name2)
#
# def test_input_three_normal_multiple_completed_tasks():
#     task_name1 = "test_multi_completed_task1"
#     task_name2 = "test_multi_completed_task2"
#     task_name3 = "test_multi_completed_task3"
#     inserting_new_task("once", task_name1, "Dec 31 by 11:59pm", "9999")
#     inserting_new_task("once", task_name2, "Dec 31 by 11:59pm", "9999")
#     inserting_new_task("once", task_name3, "Dec 31 by 11:59pm", "9999")
#     input_multi_complete_task("multi complete: " + task_name1 + " ," + task_name2 + " ," + task_name3, "multi complete:", "mc ")
#     task1 = get_task_from_completed_tasks(task_name1)
#     task2 = get_task_from_completed_tasks(task_name2)
#     task3 = get_task_from_completed_tasks(task_name3)
#     assert task1 is not None, "Task1 wasn't inserted into completed table"
#     assert task2 is not None, "Task2 wasn't inserted into completed table"
#     assert task3 is not None, "Task2 wasn't inserted into completed table"
#     delete_task(task_name1)
#     delete_task(task_name2)
#     delete_task(task_name3)
#
# # def test_input_two_normal_multiple_completed_tasks():
# #     task_name1 = "test_multi_completed_task1"
# #     task_name2 = "test_multi_completed_task2"
# #     inserting_new_task("once", task_name1, "Dec 31 by 11:59pm", "9999")
# #     inserting_new_task("once", task_name2, "Dec 31 by 11:59pm", "9999")
# #     try:
# #         with pytest.raises(Exception):
# #             input_multi_complete_task("multi complete: "+task_name1+" ,"+task_name2,"multi complete:","mc ")
# #             get_task_from_completed_tasks(task_name1)
# #             get_task_from_completed_tasks(task_name2)
# #     delete_task(task_name1)
# #     delete_task(task_name2)





