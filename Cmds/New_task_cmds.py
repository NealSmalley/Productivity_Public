import sqlite3

from Cmds.Helper_cmds import remove_cmd_from_input
from Datetime_helper import date_to_datetime
from Tables.Cur_Date_Table import get_cur_year
from Tables.Micro_Task_Table import insert_micro_task_table
#from Tables.Monthly_Table import insert_monthly_task
#from Tables.Once_Table import insert_once_task
#from Tables.Repeating_Table import insert_repeating_task
from Tables.School_Table import insert_school_table
from Tables.Shared_Table_Functions import insert_one, insert_two
from Tables.Task_Table import insert_task_table
#from Tables.Weekly_Table import insert_weekly_task
#from Tables.Year_Table import insert_yearly_task


def shortcut_new_task(cmd_without_n, letter):
    rep_dict = {
        "o": "once",
        "d": "daily",
        "w": "weekly",
        "m": "monthly",
        "y": "yearly"
    }
    letter_with_space = letter+" "
    cmd_without_second_letter = cmd_without_n.replace(letter_with_space, "", 1)
    comma_count = cmd_without_second_letter.count(",")
    if comma_count == 2:
        cmd_task_name, cmd_task_date, cmd_task_yr = [x.strip() for x in cmd_without_second_letter.split(",")]
        cmd_task_rep = rep_dict[letter]
        inserting_new_task(cmd_task_rep, cmd_task_name, cmd_task_date, cmd_task_yr)
    elif comma_count == 1:
        cmd_task_name, cmd_task_date = [x.strip() for x in cmd_without_second_letter.split(",")]
        cmd_task_rep = rep_dict[letter]
        cur_yr = get_cur_year()
        inserting_new_task(cmd_task_rep, cmd_task_name, cmd_task_date, cur_yr)
    else:
        raise Exception("Wrong number of commas for new shortcut cmd")

def input_new_task(cmd):
    if cmd.startswith("new:"):
        cmd = remove_cmd_from_input(cmd, "new:", "n")
        if "," in cmd:
            cmd_task_rep, cmd_task_name, cmd_task_date, cmd_task_yr = [x.strip() for x in cmd.split(",")]
            inserting_new_task(cmd_task_rep, cmd_task_name, cmd_task_date, cmd_task_yr)
        else:
            raise Exception("missing comma")
    elif cmd.startswith("n"):
        cmd_without_n = cmd.replace("n", "", 1).strip()
        if cmd_without_n.startswith("o "):
            shortcut_new_task(cmd_without_n, "o")
        elif cmd_without_n.startswith("d "):
            shortcut_new_task(cmd_without_n, "d")
        elif cmd_without_n.startswith("w "):
            shortcut_new_task(cmd_without_n, "w")
        elif cmd_without_n.startswith("m "):
            shortcut_new_task(cmd_without_n, "m")
        elif cmd_without_n.startswith("y "):
            shortcut_new_task(cmd_without_n, "y")
        else:
            raise Exception("missing repetition after shortcut new cmd")
    else:
        raise Exception("invalid command")

def inserting_new_task(cmd_task_rep, cmd_task_name, cmd_task_date, cmd_task_yr):
    insert_to_rep_table(cmd_task_name, cmd_task_rep)
    task_date = date_to_datetime(cmd_task_date, cmd_task_yr)
    new_task = [cmd_task_name, task_date]
    script = """
                INSERT INTO tasks (
                    name, due
                )
                VALUES (?, ?)
                """
    insert_two(new_task, script)

def input_school_task(cmd, school_cmd, school_shortcut):
    task_name = remove_cmd_from_input(cmd, school_cmd, school_shortcut)
    if "," in cmd:
        try:
            name, due, assignment_type, score, weight, class_type = [x.strip() for x in task_name.split(",")]
        except ValueError:
            raise Exception("Wrong number of inputs")
        due_datetime = date_to_datetime(due, get_cur_year())
        task = [name, due_datetime, assignment_type, score, weight, class_type]
        insert_school_table(task)
    else:
        raise Exception("Error: Missing comma")

def input_new_micro_task(cmd, new_micro_cmd, new_micro_shortcut):
    cmd = remove_cmd_from_input(cmd, new_micro_cmd, new_micro_shortcut)
    if "," in cmd:
        try:
            task_rep, micro_name, main_name, micro_date, micro_yr = [x.strip() for x in cmd.split(",")]
        except ValueError:
            raise Exception("Wrong number of inputs")
        insert_to_rep_table(micro_name, task_rep)
        task_date = date_to_datetime(micro_date, micro_yr)
        new_task = [micro_name, task_date]
        new_micro_task = [micro_name, main_name, micro_date, micro_yr]
        if insert_task_table(new_task) == "duplicate":
            raise Exception("duplicate task")
        if insert_micro_task_table(new_micro_task) == "duplicate":
            raise Exception("duplicate micro task")
        else:
            insert_micro_task_table(new_micro_task)
    else:
        raise Exception("Error: Missing comma")


def insert_to_rep_table(cmd_task_name, cmd_task_type):
    conn = sqlite3.connect("../tasks.db")
    if cmd_task_type.lower() == "once":
        script = """
            INSERT INTO once_tasks (
                name
            )
            VALUES (?)
            """
        insert_one(cmd_task_name, script)
    elif cmd_task_type.lower() == "daily":
        script = """
             INSERT INTO daily_tasks (
                 name
             )
             VALUES (?)
        """
        insert_one(cmd_task_name, script)
    elif cmd_task_type.lower() == "weekly":
        script = """
            INSERT INTO weekly_tasks (
                name
            )
            VALUES (?)
            """
        insert_one(cmd_task_name, script)
        #insert_weekly_task(conn, cmd_task_name)
    elif cmd_task_type.lower() == "monthly":
        script = """
            INSERT INTO monthly_tasks (
                name
            )
            VALUES (?)
            """
        insert_one(cmd_task_name, script)
    elif cmd_task_type.lower() == "yearly":
        script = """
            INSERT INTO yearly_tasks (
                name
            )
            VALUES (?)
            """
        insert_one(cmd_task_name, script)
        #insert_yearly_task(conn, cmd_task_name)
    script = """
            INSERT INTO repeating_tasks (
                name
            )
            VALUES (?)
            """
    insert_one(cmd_task_name, script)
