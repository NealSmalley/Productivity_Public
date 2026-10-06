from datetime import timedelta

from All_Cmds.Helper_cmds import remove_cmd_from_input
from Datetime_helper import date_to_datetime, get_now
from Tables.Cur_Date_Table import get_cur_year
from Tables.Micro_Task_Table import insert_micro_task_table
from Tables.Ordinal_Occurrence_Table import insert_ordinal_occurrence_task
from Tables.Repeating_Table import insert_repeating
from Tables.School_Table import insert_school_table
from Tables.Shared_Table_Functions import insert_one, insert_two
from Tables.Task_Table import insert_task_table



def shortcut_new_task(cmd_without_n, letter):
    date_shortcuts = [
        "someday maybe",
        "today",
        "tomorrow"
    ]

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
    #normal shortcut cmd
    if comma_count == 2:
        cmd_task_name, cmd_task_date, cmd_task_yr = [x.strip() for x in cmd_without_second_letter.split(",")]
        cmd_task_rep = rep_dict[letter]
        inserting_new_task(cmd_task_rep, cmd_task_name, cmd_task_date, cmd_task_yr)
    #no year or date shortcut
    elif comma_count == 1:
        cmd_task_name, cmd_task_date = [x.strip() for x in cmd_without_second_letter.split(",")]
        cmd_task_rep = rep_dict[letter]
        if is_date_shortcut(cmd_task_date, date_shortcuts):
            date_shortcut(cmd_task_rep, cmd_task_name, cmd_task_date)
        else:
            cur_yr = get_cur_year()
            inserting_new_task(cmd_task_rep, cmd_task_name, cmd_task_date, cur_yr)
    else:
        raise Exception("Wrong number of commas for new shortcut cmd")

def is_date_shortcut(task_date, date_shortcuts):
    for date_shortcut in date_shortcuts:
        if task_date == date_shortcut:
            return True
    else:
        return False

# def date_shortcut(cmd_task_rep, cmd_task_name, task_date):
#     if task_date == "someday maybe":
#         cmd_task_date = "Dec 31 by 11:59pm"
#         cmd_task_yr = "9999"
#         inserting_new_task(cmd_task_rep, cmd_task_name, cmd_task_date, cmd_task_yr)
#     elif task_date == "today":
#         now = get_now()
#         end_of_day = now.replace(hour=23, minute=59)
#         insert_new_task(cmd_task_name, end_of_day)
#     elif task_date == "tomorrow":
#         now = get_now()
#         tomorrow = now + timedelta(days=1)
#         end_of_tomorrow = tomorrow.replace(hour=23, minute=59)
#         insert_new_task(cmd_task_name, end_of_tomorrow)
#     else:
#         raise Exception(f"Wrong date shortcut: {task_date}")


# # cmd shortcut
#             elif cmd.count(",") == 2:
#                 rep_dict = {
#                     "o": "once",
#                     "d": "daily",
#                     "w": "weekly",
#                     "m": "monthly",
#                     "y": "yearly"
#                 }
#                 cmd_task_name, cmd_task_date, cmd_task_yr = [x.strip() for x in cmd_without_second_letter.split(",")]
#                 cmd_task_rep = rep_dict[letter]
#                 inserting_new_task(cmd_task_rep, cmd_task_name, cmd_task_date, cmd_task_yr)



def input_new_task(cmd):
    if cmd.startswith("new:"):
        if "," in cmd:
            # normal type
            if cmd.count(",") == 3:
                cmd_task_rep, cmd_task_name, cmd_task_date, cmd_task_yr = [x.strip() for x in cmd.split(",")]
                inserting_new_task(cmd_task_rep, cmd_task_name, cmd_task_date, cmd_task_yr)
            #date shortcut
            elif cmd.count(",") == 1:
                cmd_task_rep, cmd_task_name, cmd_date_shortcut = [x.strip() for x in cmd.split(",")]
                date_shortcut(cmd_task_rep, cmd_task_name, cmd_date_shortcut)
            else:
                raise Exception("Wrong number of commas for new shortcut cmd")
        else:
            raise Exception("missing comma")

        if cmd.startswith("o "):
            cmd = cmd.replace("o", "")
            shortcut_new_task(cmd, "o")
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


def insert_new_task(name, date):
    script = """
                    INSERT OR IGNORE INTO tasks (
                        name, due
                    )
                    VALUES (?, ?)
                    """
    insert_two(name, date, script)

def inserting_new_task(rep, name, date, yr):
    print(f"rep: {rep}, name: {name}, date: {date}, yr: {yr}")
    insert_to_specific_rep_table(name, rep)
    dt = date_to_datetime(date, yr)
    insert_new_task(name, dt)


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
        insert_to_specific_rep_table(micro_name, task_rep)
        insert_repeating(micro_name)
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

def day_of_week_in_cmd(cmd, cmd_task_name, occurrence_num):
    if "sunday" in cmd:
        insert_ordinal_occurrence_task(cmd_task_name, occurrence_num + " sunday")
    elif "monday" in cmd:
        insert_ordinal_occurrence_task(cmd_task_name, occurrence_num + " monday")
    elif "tuesday" in cmd:
        insert_ordinal_occurrence_task(cmd_task_name, occurrence_num + " tuesday")
    elif "wednesday" in cmd:
        insert_ordinal_occurrence_task(cmd_task_name, occurrence_num + " wednesday")
    elif "thursday" in cmd:
        insert_ordinal_occurrence_task(cmd_task_name, occurrence_num + " thursday")
    elif "friday" in cmd:
        insert_ordinal_occurrence_task(cmd_task_name, occurrence_num + " friday")
    elif "saturday" in cmd:
        insert_ordinal_occurrence_task(cmd_task_name, occurrence_num + " saturday")


def insert_to_specific_rep_table(cmd_task_name, cmd_task_type):
    if cmd_task_type.lower() == "once":
        script = """
            INSERT OR IGNORE INTO once_tasks (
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
    elif cmd_task_type.lower().startswith("first"):
        occurrence_num = "first"
        cmd = cmd_task_type.lower().replace("first", "")
        day_of_week_in_cmd(cmd, cmd_task_name, occurrence_num)
    elif cmd_task_type.lower().startswith("second"):
        occurrence_num = "second"
        cmd = cmd_task_type.lower().replace("second", "")
        day_of_week_in_cmd(cmd, cmd_task_name, occurrence_num)
    elif cmd_task_type.lower().startswith("third"):
        occurrence_num = "third"
        cmd = cmd_task_type.lower().replace("third", "")
        day_of_week_in_cmd(cmd, cmd_task_name, occurrence_num)
    elif cmd_task_type.lower().startswith("fourth"):
        occurrence_num = "fourth"
        cmd = cmd_task_type.lower().replace("fourth", "")
        day_of_week_in_cmd(cmd, cmd_task_name, occurrence_num)
    elif cmd_task_type.lower().startswith("fifth"):
        occurrence_num = "fifth"
        cmd = cmd_task_type.lower().replace("fifth", "")
        day_of_week_in_cmd(cmd, cmd_task_name, occurrence_num)



