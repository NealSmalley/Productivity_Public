from datetime import timedelta

import pytest

from All_Cmds.Delete_cmds import delete_task
from All_Cmds.New_task_cmds import inserting_new_task, input_new_task
from Datetime_helper import get_now
from Inputs import new_options
from Tables.Cur_Date_Table import get_cur_year
from Tables.Micro_Task_Table import insert_micro_task_table, get_micro_task
from Tables.Repeating_Table import get_rep_task, insert_repeating
from Tables.Task_Table import get_task_from_task_table
from Tests.Input_helper import new_one_param_normal, new_one_param_short, new_two_param_normal, new_two_param_short


#run this in terminal to run all tests
#python -m pytest -v Tests/test_New.py



def test_new():
    name = "test_new"
    delete_task(name)
    result = new_options("new: once, "+name+", Aug 21 by 11:59pm, 2026, 9, computer")
    if result[0] != "new":
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected new")
    if result[1] != "once":
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected once")
    if result[2] != "test_new":
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected test_new")
    if result[3] != "Aug 21 by 11:59pm":
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected Aug 21 by 11:59pm")
    if result[4] != "2026":
        raise Exception(f"Test Failed: result[4] is {result[4]}, expected 2026")
    if result[5] != "9":
        raise Exception(f"Test Failed: result[5] is {result[5]}, expected 9")
    if result[6] != "computer":
        raise Exception(f"Test Failed: result[6] is {result[6]}, expected computer")
def test_new_today():
    name = "test_new_today"
    date_shortcut = "today"
    now = get_now()
    yr = get_cur_year()
    date = now.replace(hour=23, minute=59)
    new_date_shortcuts(name, date_shortcut, date, yr)
def test_new_tomorrow():
    name = "test_new_tomorrow"
    date_shortcut = "tomorrow"
    now = get_now()
    yr = get_cur_year()
    tomorrow = now + timedelta(days=1)
    date = tomorrow.replace(hour=23, minute=59)
    new_date_shortcuts(name, date_shortcut, date, yr)
def test_new_someday_maybe():
    name = "test_new_someday_maybe"
    date_shortcut = "someday maybe"
    date = "Dec 31 by 11:59pm"
    yr = "9999"
    new_date_shortcuts(name, date_shortcut, date, yr)

def test_new_ordinal_occurrence():
    cmd_type = "new"
    rep = "first monday"
    name = "test_new_ordinal_occurrence"
    date = "Aug 3 by 11:59pm"
    yr = "2026"
    importance = "9"
    location = "computer"

    delete_task(name)
    result = new_options(cmd_type + ": "+ rep +", " + name + ", " + date + ", "+ yr +", "+importance+", "+location)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected "+str(cmd_type))
    if result[1] != rep:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected "+str(rep))
    if result[2] != name:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected "+str(name))
    if result[3] != date:
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected "+str(date))
    if result[4] != yr:
        raise Exception(f"Test Failed: result[4] is {result[4]}, expected "+str(yr))
    if result[5] != importance:
        raise Exception(f"Test Failed: result[5] is {result[5]}, expected "+str(importance))
    if result[6] != location:
        raise Exception(f"Test Failed: result[6] is {result[6]}, expected "+str(location))

def new_date_shortcuts(name, date_shortcut, date, yr):
    delete_task(name)
    result = new_options("new: once, " + name + ", "+ date_shortcut +", 9, computer")
    print(f"result: {result}")

def test_no():
    name = "test_no"
    rep = "once"
    shortcut = "no "
    n_shortcuts(name, rep, shortcut)
def test_nd():
    name = "test_nd"
    rep = "daily"
    shortcut = "nd "
    n_shortcuts(name, rep, shortcut)
def test_nw():
    name = "test_nw"
    rep = "weekly"
    shortcut = "nw "
    n_shortcuts(name, rep, shortcut)
def test_nm():
    name = "test_nm"
    rep = "monthly"
    shortcut = "nm "
    n_shortcuts(name, rep, shortcut)
def test_ny():
    name = "test_ny"
    rep = "yearly"
    shortcut = "ny "
    n_shortcuts(name, rep, shortcut)

def test_new_micro():
    #[cmd_type, rep, micro_name, main_name, date, yr]
    #new micro: once, test_new_micro, test_new_main,  Aug 21 by 11:59pm, 2026
    cmd_type = "new micro"
    name = "test_new_micro"
    main = "test_new_main"
    delete_task(name)
    result = new_options(cmd_type+": once, " + name + ", "+ main + ", Aug 21 by 11:59pm, 2026")
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected new")
    if result[1] != "once":
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected once")
    if result[2] != name:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected test_new")
    if result[3] != main:
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected Aug 21 by 11:59pm")
    if result[4] != "Aug 21 by 11:59pm":
        raise Exception(f"Test Failed: result[4] is {result[4]}, expected 2026")
    if result[5] != "2026":
        raise Exception(f"Test Failed: result[5] is {result[5]}, expected 9")

def test_nmi():
    # [cmd_type, rep, micro_name, main_name, date, yr]
    # nmi once, test_new_micro, test_new_main,  Aug 21 by 11:59pm, 2026
    cmd_std = "new micro"
    cmd_type = "nmi"
    rep = "once"
    name = "test_nmi"
    main = "test_new_main"
    nmi_normal(cmd_std, cmd_type, name, rep, main)
def test_nmio():
    # nmio test_nmio, test_new_main, Aug 21 by 11:59pm, 2026
    cmd_std = "new micro"
    cmd_type = "nmi"
    rep = "once"
    name = "test_nmio"
    main = "test_new_main"
    nmi_shortcuts(cmd_std, cmd_type, name, rep, main)
def test_nmid():
    # [cmd_type, rep, micro_name, main_name, date, yr]
    # nmid test_nmid, test_new_main, Aug 21 by 11:59pm, 2026
    cmd_std = "new micro"
    cmd_type = "nmi"
    rep = "daily"
    name = "test_nmid"
    main = "test_new_main"
    nmi_shortcuts(cmd_std, cmd_type, name, rep, main)
def test_nmiw():
    # [cmd_type, rep, micro_name, main_name, date, yr]
    # nmiw test_nmiw, test_new_main, Aug 21 by 11:59pm, 2026
    cmd_std = "new micro"
    cmd_type = "nmi"
    rep = "weekly"
    name = "test_nmiw"
    main = "test_new_main"
    nmi_shortcuts(cmd_std, cmd_type, name, rep, main)
def test_nmim():
    # [cmd_type, rep, micro_name, main_name, date, yr]
    # nmim test_nmim, test_new_main, Aug 21 by 11:59pm, 2026
    cmd_std = "new micro"
    cmd_type = "nmi"
    rep = "monthly"
    name = "test_nmim"
    main = "test_new_main"
    nmi_shortcuts(cmd_std, cmd_type, name, rep, main)
def test_nmiy():
    # [cmd_type, rep, micro_name, main_name, date, yr]
    # nmiy test_nmiy, test_new_main, Aug 21 by 11:59pm, 2026
    cmd_std = "new micro"
    cmd_type = "nmi"
    rep = "yearly"
    name = "test_nmiy"
    main = "test_new_main"
    nmi_shortcuts(cmd_std, cmd_type, name, rep, main)
def nmi_shortcuts(cmd_std, cmd_type, name, rep, main):
    delete_task(name)
    result = new_options(cmd_type + rep[0]+" " + name + ", " + main + ", Aug 21 by 11:59pm, 2026")
    if result[0] != cmd_std:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected "+ cmd_std)
    if result[1] != rep:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected "+ rep)
    if result[2] != name:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected "+name)
    if result[3] != main:
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected Aug 21 by 11:59pm")
    if result[4] != "Aug 21 by 11:59pm":
        raise Exception(f"Test Failed: result[4] is {result[4]}, expected 2026")
    if result[5] != "2026":
        raise Exception(f"Test Failed: result[5] is {result[5]}, expected 9")
def nmi_normal(cmd_std, cmd_type, name, rep, main):
    delete_task(name)
    result = new_options(cmd_type + " "+rep+", " + name + ", " + main + ", Aug 21 by 11:59pm, 2026")
    if result[0] != cmd_std:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected "+ cmd_std)
    if result[1] != rep:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected "+rep)
    if result[2] != name:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected "+name)
    if result[3] != main:
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected Aug 21 by 11:59pm")
    if result[4] != "Aug 21 by 11:59pm":
        raise Exception(f"Test Failed: result[4] is {result[4]}, expected 2026")
    if result[5] != "2026":
        raise Exception(f"Test Failed: result[5] is {result[5]}, expected 9")

def test_new_habit():
    #[cmd_type, name]
    # new habit: test_new_habit
    cmd_type = "new habit"
    name = "test_new_habit"
    delete_task(name)
    new_one_param_normal(cmd_type, name)
def test_nh():
    cmd_shrt = "nh"
    cmd_type = "new habit"
    name = "test_nh"
    new_one_param_short(cmd_type, name, cmd_shrt)

def test_new_school():
    #[cmd_type, name, due, assignment_type, score, weight, class_type]
    cmd_type = "new school"
    name = "test_new_school"
    due = "Aug 21 by 11:59pm"
    assignment_type = "homework"
    score = "50"
    weight = "1"
    class_type = "cs1000"
    delete_task(name)
    result = new_options(cmd_type + ":" + name + ", " + due + ", " + assignment_type + ", " + score + ", " + weight + ", " + class_type)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    if result[2] != due:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + due)
    if result[3] != assignment_type:
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected " + assignment_type)
    if result[4] != score:
        raise Exception(f"Test Failed: result[4] is {result[4]}, expected " + score)
    if result[5] != weight:
        raise Exception(f"Test Failed: result[5] is {result[5]}, expected " + weight)
    if result[6] != class_type:
        raise Exception(f"Test Failed: result[6] is {result[6]}, expected " + class_type)
    print(f"result is {result}")
def test_nsc():
    # [cmd_type, name, due, assignment_type, score, weight, class_type]
    cmd_type = "new school"
    cmd_shrt = "nsc"
    name = "test_new_school"
    due = "Aug 21 by 11:59pm"
    assignment_type = "homework"
    score = "50"
    weight = "1"
    class_type = "cs1000"
    delete_task(name)
    result = new_options(cmd_shrt + " " + name + ", " + due + ", " + assignment_type + ", " + score + ", " + weight + ", " + class_type)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    if result[2] != due:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + due)
    if result[3] != assignment_type:
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected " + assignment_type)
    if result[4] != score:
        raise Exception(f"Test Failed: result[4] is {result[4]}, expected " + score)
    if result[5] != weight:
        raise Exception(f"Test Failed: result[5] is {result[5]}, expected " + weight)
    if result[6] != class_type:
        raise Exception(f"Test Failed: result[6] is {result[6]}, expected " + class_type)
    print(f"result is {result}")

def test_new_food():
    # [cmd_type, name]
    # new habit: test_new_habit
    cmd_type = "new food"
    name = "test_new_food"
    new_one_param_normal(cmd_type, name)
def test_nf():
    cmd_shrt = "nf"
    cmd_type = "new food"
    name = "test_new_food"
    new_one_param_short(cmd_type, name, cmd_shrt)

def test_new_note():
    # [cmd_type, name, second_param]
    cmd_type = "new note"
    name = "test_new_note"
    second_param = "new description"
    new_two_param_normal(cmd_type, name, second_param)
def test_nn():
    cmd_shrt = "nn"
    cmd_type = "new note"
    name = "test_new_note"
    second_param = "new description"
    new_two_param_short(cmd_type, name, second_param, cmd_shrt)

def test_new_start_time():
    #[cmd_type, name, date, yr]
    #new start_time: test_new_start_time, Aug 20 by 10:00pm, 2026
    cmd_type = "new start time"
    name = "test_new_start_time"
    date = "Aug 20 by 10:00pm"
    yr = "2026"
    delete_task(name)
    result = new_options(cmd_type + ":" + name + ", " + date + ", " + yr)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    if result[2] != date:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + date)
    if result[3] != yr:
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected " + yr)
    print(f"result is {result}")
def test_nst():
    cmd_shrt = "nst"
    cmd_type = "new start time"
    name = "test_nst"
    date = "Aug 20 by 10:00pm"
    yr = "2026"
    delete_task(name)
    result = new_options(cmd_shrt + " " + name + ", " + date + ", " + yr)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    if result[2] != date:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + date)
    if result[3] != yr:
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected " + yr)
    print(f"result is {result}")

def test_new_location():
    # [cmd_type, name, location]
    # new location: test_new_location, test_location
    cmd_type = "new location"
    name = "test_new_location"
    location = "test_location"
    delete_task(name)
    result = new_options(cmd_type + ":" + name + ", " + location)
    if result[0] != cmd_type:
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected " + cmd_type)
    if result[1] != name:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected " + name)
    if result[2] != location:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected " + location)
    print(f"result is {result}")
def test_nl():
    cmd_shrt = "nl"
    cmd_type = "new location"
    name = "test_new_location"
    second_param = "test_location"
    new_two_param_short(cmd_type, name, second_param, cmd_shrt)

def test_new_event():
    # [cmd_type, name]
    # new event: test_new_event
    cmd_type = "new event"
    name = "test_new_event"
    new_one_param_normal(cmd_type, name)
def test_ne():
    cmd_shrt = "nev"
    cmd_type = "new event"
    name = "test_new_event_shrt"
    new_one_param_short(cmd_type, name, cmd_shrt)

def test_new_importance():
    cmd_type = "new importance"
    name = "test_new_importance"
    importance = "test_importance"
    new_two_param_normal(cmd_type, name, importance)
def test_ni():
    cmd_shrt = "ni"
    cmd_type = "new importance"
    name = "test_new_importance"
    importance = "test_importance"
    new_two_param_short(cmd_type, name, importance, cmd_shrt)

def test_new_simple_food():
    cmd_type = "new simple food"
    name = "test_new_simple_food"
    new_one_param_normal(cmd_type, name)
def test_nsf():
    cmd_shrt = "nsf"
    cmd_type = "new simple food"
    name = "test_new_simple_food"
    new_one_param_short(cmd_type, name, cmd_shrt)

def test_new_recipe():
    #[cmd_type, name, ingredients]
    cmd_type = "new recipe"
    name = "test_new_recipe"
    ingredients = "test_new_ingredients"
    new_two_param_normal(cmd_type, name, ingredients)
def test_nr():
    cmd_shrt = "nr"
    cmd_type = "new recipe"
    name = "test_new_recipe_shrt"
    ingredients = "test_new_ingredients_shrt"
    new_two_param_normal(cmd_type, name, ingredients)







def n_shortcuts(name, rep, shortcut):
    delete_task(name)
    result = new_options(shortcut + name + ", Aug 21 by 11:59pm, 2026, 9, computer")
    if result[0] != "new":
        raise Exception(f"Test Failed: result[0] is {result[0]}, expected new")
    if result[1] != rep:
        raise Exception(f"Test Failed: result[1] is {result[1]}, expected "+str(rep))
    if result[2] != name:
        raise Exception(f"Test Failed: result[2] is {result[2]}, expected "+str(name))
    if result[3] != "Aug 21 by 11:59pm":
        raise Exception(f"Test Failed: result[3] is {result[3]}, expected Aug 21 by 11:59pm")
    if result[4] != "2026":
        raise Exception(f"Test Failed: result[4] is {result[4]}, expected 2026")
    if result[5] != "9":
        raise Exception(f"Test Failed: result[5] is {result[5]}, expected 9")
    if result[6] != "computer":
        raise Exception(f"Test Failed: result[6] is {result[6]}, expected computer")
    print(f"result: {result}")




# def test_inserting_task_into_task_table():
#     task_name = "test_create_new_task"
#     delete_task(task_name)
#     try:
#         inserting_new_task("once", task_name, "Dec 31 by 11:59pm", "9999")
#         task = get_task_from_task_table(task_name)
#         assert task is not None, "Task wasn't inserted into task table"
#     finally:
#         delete_task(task_name)
#
# def test_inserting_task_into_rep_table():
#     delete_task("test_create_new_task")
#     insert_repeating("test_create_new_task")
#     rep_task = get_rep_task("test_create_new_task")
#     assert rep_task is not None, "Task wasn't inserted into repeating table"
#     delete_task("test_create_new_task")
#
# #input_new_task() - normal
#
# def test_bad_input_cmd_for_input_new_task():
#     with pytest.raises(Exception):
#         input_new_task("z")
#
# def test_normal_input_cmd_for_input_new_task():
#     input_new_task("new: once, test_create_new_task, Dec 31 by 11:59pm, 9999")
#     task = get_task_from_task_table("test_create_new_task")
#     assert task is not None, "new normal task wasn't inserted into task table"
#     delete_task("test_create_new_task")
#
# def test_no_rep_for_normal_input_new_task():
#     with pytest.raises(Exception):
#         input_new_task("new: , test_create_new_task, Dec 31 by 11:59pm")
#
# def test_wrong_rep_for_normal_input_new_task():
#     with pytest.raises(Exception):
#         input_new_task("new: wrong, test_create_new_task, Dec 31 by 11:59pm")
#
# def test_missing_comma_normal_input_cmd_for_input_new_task():
#     with pytest.raises(Exception):
#         input_new_task("new: once test_create_new_task, Dec 31 by 11:59pm")
#
# def test_too_many_commas_normal_input_cmd_for_input_new_task():
#     with pytest.raises(Exception):
#         input_new_task("new: once, test_create_new_task, Dec 31 by 11:59pm, 9999, 9999")
#
#
#
# #input_new_task() - shortcut
#
# def test_shortcut_input_cmd_for_input_new_task():
#     input_new_task("no test_create_new_task, Dec 31 by 11:59pm, 9999")
#     task = get_task_from_task_table("test_create_new_task")
#     assert task is not None, "new shortcut task wasn't inserted into task table"
#     delete_task("test_create_new_task")
#
# def test_no_rep_shortcut_input_cmd_for_input_new_task():
#     with pytest.raises(Exception):
#         input_new_task("n test_create_new_task, Dec 31 by 11:59pm, 9999")
#
# def test_bad_rep_shortcut_input_cmd_for_input_new_task():
#     with pytest.raises(Exception):
#         input_new_task("nZ test_create_new_task, Dec 31 by 11:59pm, 9999")
#
# def test_missing_comma_shortcut_input_cmd_for_input_new_task():
#     with pytest.raises(Exception):
#         input_new_task("n test_create_new_task, Dec 31 by 11:59pm")
#
# def test_too_many_commas_shortcut_input_cmd_for_input_new_task():
#     with pytest.raises(Exception):
#         input_new_task("n test_create_new_task, Dec 31 by 11:59pm, 9999, 9999")
#
# #micro tasks
#
# def test_insert_micro_task_table():
#     task = ["test_micro_name","test_main_name", "Dec 31 by 11:59pm", "9999"]
#     insert_micro_task_table(task)
#     micro_task = get_micro_task("test_micro_name")
#     assert micro_task is not None
#     delete_task("test_micro_name")

