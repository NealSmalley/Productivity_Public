import pytest

from All_Cmds.Complete_cmds import complete_individual_task
from All_Cmds.Delete_cmds import delete_task
from All_Cmds.New_task_cmds import inserting_new_task
from Tables.Completed_Table import get_task_from_completed_tasks, delete_completed_task
from Tables.Daily_Table import get_daily_task, delete_daily_task
from Tables.Micro_Task_Table import get_micro_task, delete_micro_task, insert_micro_task_table
from Tables.Monthly_Table import get_monthly_task, delete_monthly_task
from Tables.Once_Table import get_once_task, delete_once_task
from Tables.Repeating_Table import get_rep_task, delete_repeating_task
from Tables.School_Table import insert_school_table, delete_school_task
from Tables.Shared_Table_Functions import get_conn
from Tables.Task_Table import get_task_from_task_table, delete_task_from_task_table
from Tables.Weekly_Table import get_weekly_task, delete_weekly_task
from Tests.Input_helper import delete_one_param_normal
from turso_http import execute


#run this in terminal to run all tests
#python -m pytest -v Tests/test_Delete.py

# def test_drop_food_table():
#     execute("DROP TABLE IF EXISTS food_tasks")


def test_delete():
    cmd_type = "delete"
    name = "test_delete_name"
    delete_one_param_normal(cmd_type, name)

def test_d():
    cmd_type = "delete"
    name = "test_delete_name"
    delete_one_param_normal(cmd_type, name)


# def test_delete_task_func_for_task_table():
#     task_name = "test_create_delete_task"
#     try:
#         inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_task(task_name)
#         with pytest.raises(Exception):
#             get_task_from_task_table(task_name)
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_func_for_micro_task_table():
#     task_name = "test_micro_name"
#     task = [task_name, "test_main_name", "Dec 31 by 11:59pm", "9999"]
#     try:
#         insert_micro_task_table(task)
#         delete_micro_task(task_name)
#         micro_task = get_micro_task(task_name)
#         assert micro_task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_func_for_completed_table():
#     task_name = "test_create_new_task"
#     try:
#         inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
#         complete_individual_task(task_name)
#         delete_task(task_name)
#         task = get_task_from_completed_tasks(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_func_for_daily_table():
#     task_name = "test_create_daily_task"
#     try:
#         inserting_new_task("daily", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_task(task_name)
#         task = get_daily_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_func_for_weekly_table():
#     task_name = "test_create_weekly_task"
#     try:
#         inserting_new_task("weekly", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_task(task_name)
#         task = get_weekly_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_func_for_monthly_table():
#     task_name = "test_create_monthly_task"
#     try:
#         inserting_new_task("monthly", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_task(task_name)
#         task = get_monthly_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
#
# def test_delete_task_func_for_once_table():
#     task_name = "test_create_once_task"
#     try:
#         inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_task(task_name)
#         task = get_once_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_fun_for_repeating_table():
#     task_name = "test_create_rep_task"
#     try:
#         inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_task(task_name)
#         task = get_rep_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_func_for_school_task():
#     task_name = "test_create_school_task"
#     try:
#         task = ["test_school_task", "Dec 11 by 11:59pm, 9999", "project", "15", "cs312"]
#         insert_school_table(task)
#         delete_task(task_name)
#         task = get_rep_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
#
#
#
#
#
# def test_delete_task_from_task_table():
#     task_name = "test_create_delete_task"
#     try:
#         inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_task_from_task_table(task_name)
#         with pytest.raises(Exception):
#             get_task_from_task_table("test_create_new_task")
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_from_micro_task_table():
#     task_name = "test_micro_name"
#     try:
#         task = [task_name, "test_main_name", "Dec 31 by 11:59pm", "9999"]
#         insert_micro_task_table(task)
#         delete_micro_task(task_name)
#         micro_task = get_micro_task(task_name)
#         assert micro_task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_from_completed_table():
#     task_name = "test_create_new_task"
#     try:
#         inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
#         complete_individual_task(task_name)
#         delete_completed_task(task_name)
#         task = get_task_from_completed_tasks(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_from_daily_table():
#     task_name = "test_create_daily_task"
#     try:
#         inserting_new_task("daily", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_daily_task(task_name)
#         delete_task(task_name)
#         task = get_daily_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_from_weekly_table():
#     task_name = "test_create_weekly_task"
#     try:
#         inserting_new_task("weekly", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_weekly_task(task_name)
#         task = get_weekly_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_from_monthly_table():
#     task_name = "test_create_monthly_task"
#     try:
#         inserting_new_task("monthly", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_monthly_task(task_name)
#         task = get_monthly_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_from_once_table():
#     task_name = "test_create_once_task"
#     try:
#         inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_once_task(task_name)
#         task = get_once_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_from_repeating_table():
#     task_name = "test_create_rep_task"
#     try:
#         inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
#         delete_repeating_task(task_name)
#         task = get_rep_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
#
# def test_delete_task_from_school_task():
#     task_name = "test_create_school_task"
#     try:
#         task = ["test_school_task", "Dec 11 by 11:59pm, 9999", "project", "15", "cs312"]
#         insert_school_table(task)
#         delete_school_task(task_name)
#         task = get_rep_task(task_name)
#         assert task is None
#     finally:
#         delete_task(task_name)
