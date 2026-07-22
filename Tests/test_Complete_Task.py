import pytest

from Cmds.Complete_cmds import complete_individual_task, input_complete_task, input_multi_complete_task
from Cmds.Delete_cmds import delete_task
from Cmds.New_task_cmds import inserting_new_task
from Tables.Completed_Table import get_task_from_completed_tasks
from Tables.Task_Table import get_task_from_task_table


#complete_individual_task()
def test_complete_task_into_completed_table():
    inserting_new_task("once", "test_completed_task", "Dec 31 by 11:59pm", "9999")
    complete_individual_task("test_completed_task")
    task = get_task_from_completed_tasks("test_completed_task")
    assert task is not None, "Task wasn't inserted into completed table"
    delete_task("test_completed_task")

def test_complete_task_not_in_tasks_table():
    task_name = "test_completed_task"
    try:
        inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
        complete_individual_task(task_name)
        task = get_task_from_task_table(task_name)
        assert task is None, "Task wasn't removed from task table"
    finally:
        delete_task(task_name)

def test_wrong_task_for_completed_task():
    try:
        with pytest.raises(Exception):
            inserting_new_task("once", "test_completed_task", "Dec 31 by 11:59pm", "9999")
            complete_individual_task("test_wrong_task")
    finally:
        delete_task("test_completed_task")

#input_completed_task()
def test_input_completed_task():
    inserting_new_task("once", "test_completed_task", "Dec 31 by 11:59pm", "9999")
    input_complete_task("complete: test_completed_task", "complete:", "c ")
    task = get_task_from_completed_tasks("test_completed_task")
    assert task is not None, "Task from input_complete_task wasn't inserted into completed table"
    delete_task("test_completed_task")

def test_bad_cmd_input_completed_task():
    try:
        with pytest.raises(Exception):
            inserting_new_task("once", "test_completed_task", "Dec 31 by 11:59pm", "9999")
            input_complete_task("bad cmd: test_completed_task", "complete:", "c ")
    finally:
        delete_task("test_completed_task")

def test_wrong_task_input_completed_task():
    try:
        with pytest.raises(Exception):
            inserting_new_task("once", "test_completed_task", "Dec 31 by 11:59pm", "9999")
            input_complete_task("complete: non_existent_task", "complete:", "c ")
    finally:
        delete_task("test_completed_task")

#input_multi_complete_task()
def test_input_two_normal_multiple_completed_tasks():
    task_name1 = "test_multi_completed_task1"
    task_name2 = "test_multi_completed_task2"
    inserting_new_task("once", task_name1, "Dec 31 by 11:59pm", "9999")
    inserting_new_task("once", task_name2, "Dec 31 by 11:59pm", "9999")
    input_multi_complete_task("multi complete: "+task_name1+" ,"+task_name2,"multi complete:","mc ")
    task1 = get_task_from_completed_tasks(task_name1)
    task2 = get_task_from_completed_tasks(task_name2)
    assert task1 is not None, "Task1 wasn't inserted into completed table"
    assert task2 is not None, "Task2 wasn't inserted into completed table"
    delete_task(task_name1)
    delete_task(task_name2)

def test_input_three_normal_multiple_completed_tasks():
    task_name1 = "test_multi_completed_task1"
    task_name2 = "test_multi_completed_task2"
    task_name3 = "test_multi_completed_task3"
    inserting_new_task("once", task_name1, "Dec 31 by 11:59pm", "9999")
    inserting_new_task("once", task_name2, "Dec 31 by 11:59pm", "9999")
    inserting_new_task("once", task_name3, "Dec 31 by 11:59pm", "9999")
    input_multi_complete_task("multi complete: " + task_name1 + " ," + task_name2 + " ," + task_name3, "multi complete:", "mc ")
    task1 = get_task_from_completed_tasks(task_name1)
    task2 = get_task_from_completed_tasks(task_name2)
    task3 = get_task_from_completed_tasks(task_name3)
    assert task1 is not None, "Task1 wasn't inserted into completed table"
    assert task2 is not None, "Task2 wasn't inserted into completed table"
    assert task3 is not None, "Task2 wasn't inserted into completed table"
    delete_task(task_name1)
    delete_task(task_name2)
    delete_task(task_name3)

# def test_input_two_normal_multiple_completed_tasks():
#     task_name1 = "test_multi_completed_task1"
#     task_name2 = "test_multi_completed_task2"
#     inserting_new_task("once", task_name1, "Dec 31 by 11:59pm", "9999")
#     inserting_new_task("once", task_name2, "Dec 31 by 11:59pm", "9999")
#     try:
#         with pytest.raises(Exception):
#             input_multi_complete_task("multi complete: "+task_name1+" ,"+task_name2,"multi complete:","mc ")
#             get_task_from_completed_tasks(task_name1)
#             get_task_from_completed_tasks(task_name2)
#     delete_task(task_name1)
#     delete_task(task_name2)





