import pytest


from Tests.Input_helper import delete_one_param_normal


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
