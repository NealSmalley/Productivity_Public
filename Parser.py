from Parser_canvas import assign_types_canvas, names_canvas, due_canvas, score_canvas, assign_type_matches_finder
from Parser_learningsuite import types_learningsuite, names_learningsuite, score_learningsuite, due_learningsuite, line_getter
from Tables.Completed_Classes_Table import get_all_completed_classes
from Tables.Completed_Table import get_task_from_completed_tasks
from Tables.Cur_Date_Table import get_cur_year
from Tables.Importance_Table import insert_importance
from Tables.Location_Table import add_location, insert_location
from Tables.Once_Table import insert_once_task, insert_school_assignment_into_once_task
from Tables.School_Table import create_school_table, insert_school_table
from Datetime_helper import date_to_datetime, date_to_datetime_each

from Tables.Task_Table import insert_task_table, insert_school_assignment_into_task_table, get_task_from_task_table, \
    get_task_from_task_table_no_error
import re

from turso_http import make_execute_request, execute_pipeline, fetch_all


def all_detail_lists_canvas(lines, class_name):
    all_assignments = []
    i = 0
    while i < len(lines):
        name = lines[i]
        #print("name: "+str(name))
        type = lines[i+1]
        #print("type: " + str(type))
        date, i = check_if_due_date_exists(lines, class_name, i)
        #print("date: " + str(date))
        score, i = check_for_score(lines, i)
        assignment = [name, date, type, score, class_name]
        all_assignments.append(assignment)
    return all_assignments

def check_for_score(lines, i):
    if "/" in lines[i + 3]:
        score = get_score_num(lines[i + 3])
        i += 4
        return score, i
        print("score: " + str(score))
    elif "/" in lines[i + 4]:
        score = get_score_num(lines[i + 4])
        i += 5
        #print("score: " + str(score))
        return score, i
    else:
        raise Exception("Can't find score")

def check_if_due_date_exists(lines, class_name, i):
    classes_last_day = {
        "cs312": "Apr 15 by 11:59pm",
        "phil211": "Apr 15 by 11:59pm",
        "cs404": "Apr 15 by 11:59pm",
        "hist205": "Apr 15 by 11:59pm",
        "swell102": "Aug 10 by 11:59pm"
    }
    if "Click to test a different score" in lines[i + 2]:
        # no due date
        date = classes_last_day[class_name]
        i -= 1
    else:
        date = match_due_date(lines[i + 2])
    return date, i

def get_score_num(assign_score):
    match = re.search(r'(\d+)\s*$', assign_score)
    if match:
        return match.group(1)
    else:
        raise Exception("score match not found. assign_score: "+str(assign_score))

def match_due_date(due_date_line):
    match = re.search(r'^[A-Za-z]{3}\s+\d{1,2}\s+(?:by|at)\s+\d{1,2}:\d{2}(?:am|pm)', due_date_line)
    if match:
        return match.group(0)
    else:
        raise Exception("due date match not found. due_date_line: "+str(due_date_line))

def canvas_or_learningsuite(lines, file, class_name):
    if "canvas" in file.lower():
        return all_detail_lists_canvas(lines, class_name)
    elif "learningsuite" in file.lower():
        return all_detail_lists_learning_suite(lines, file, class_name)
    else:
        raise Exception("Error: filename doesn't match canvas or learningsuite: "+file)

def add_dates(all_assign_no_dates, lines, class_name):
    class_years = {
        "cs312": 2026,
        "phil211": 2026,
        "cs404": 2026,
        "hist205": 2026,
        "swell102": 2026
    }
    month_to_num = {
        "Jan": 1,
        "Feb": 2,
        "Mar": 3,
        "Apr": 4,
        "May": 5,
        "Jun": 6,
        "Jul": 7,
        "Aug": 8,
        "Sep": 9,
        "Oct": 10,
        "Nov": 11,
        "Dec": 12,
    }
    dates = []
    for line in lines:
        pattern = r"^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) ([1-9]|[12]\d|3[01]) (0?[1-9]|1[0-2]):([0-5]\d) (?:am|pm) [A-Z]{3}$"
        match = re.match(pattern, line)
        if match:
            yr = int(class_years[class_name])
            mon_str = match.group(1)
            day = int(match.group(2))
            hr = int(match.group(3))
            min = int(match.group(4))
            sec = 0

            datetime = date_to_datetime_each(yr, month_to_num[mon_str], day, hr, min, sec)
            dates.append(datetime)
    for i in range(len(all_assign_no_dates)):
        all_assign_no_dates[i].insert(1, dates[i])
    return all_assign_no_dates

def all_detail_lists_learning_suite(lines, file, class_name):
    print("all_detail_lists_learning_suite")
    if is_what_if_pg(file, class_name):
        all_assign_no_dates = create_all_assign_no_dates(lines, class_name)
        assign_pg_file = change_to_assignment_pg(file, class_name)
        assign_pg_lines = line_getter(assign_pg_file)
        all_assignments = add_dates(all_assign_no_dates, assign_pg_lines, class_name)
        return all_assignments
    else:
        raise Exception("neither what if page or assignment page. file: "+str(file)+" class_name: "+str(class_name))

def create_all_assign_no_dates(lines, class_name):
    class_assign_types = {
        "cs312": ["Projects", "Midterm", "Final", "Homework Assignments", "Assignments", "Practice"],
        "phil211": ["Lectures", "In class Assignments", "Quizzes", "Assignments"],
        "cs404": ["Quizzes", "Reading Summaries", "Analyses", "Group Presentation", "Exams",
                  "Attendance/Participation"],
        "hist205": ["Assignments"],
        "swell102": ["Assignments", "Discussions", "Quizzes", "Final Exam", "Checklist Quiz"]
    }
    all_assign_no_dates = []
    assign_types = class_assign_types[class_name]
    last_assign_type = ""
    i = 0
    #print("len: "+str(len(lines)))
    while i <= len(lines) - 1:
        #line = lines[i]
        type, i = assign_type_checker(assign_types, lines, last_assign_type, i)
        last_assign_type = type
        #print("new type: "+str(type))
        name, i = assign_name_checker(assign_types, lines, i)
        #print("new name: "+str(name))
        score, i = assign_score_checker(lines, i)
        #print("new score: "+str(score))
        assignment = [name, type, score, class_name]
        #print("new assignment: "+str(assignment))
        all_assign_no_dates.append(assignment)
    return all_assign_no_dates


def assign_score_checker(lines, i):
    while i < len(lines) and "/" not in lines[i]:
        i += 1

    if i >= len(lines):
        raise Exception("Couldn't find the '/' line before the score")

    i += 1  # move after "/"

    if i >= len(lines):
        return "", i

    # Extra credit case: / + 25
    if lines[i] == "+":
        i += 1

        # If there is no number after '+', return blank score
        if i >= len(lines) or not lines[i].replace(".", "", 1).isdigit():
            return "", i

    score = lines[i]
    i += 1

    while i < len(lines) and ("/" in lines[i] or "%" in lines[i] or lines[i] == "+"):
        i += 1

    return score, i


def assign_name_checker(assign_types, lines, i):
    while i < len(lines) and (("%" in lines[i]) or ("/" in lines[i])):
        i += 1
    if i >= len(lines):
        raise Exception("No assignment name found")
    if not assign_type_checker_boolean(assign_types, lines[i]):
        return lines[i], i + 1
    raise Exception("not the assignment name. lines[i]: " + str(lines[i]))

def assign_type_checker(assign_types, lines, last_assign_type, i):
    while i < len(lines) and (("%" in lines[i]) or ("/" in lines[i])):
        i += 1
    if i >= len(lines):
        return last_assign_type, i
    for assign_type in assign_types:
        if assign_type == lines[i]:
            return assign_type, i + 1
    return last_assign_type, i

def assign_type_checker_boolean(assign_types, line):
    for assign_type in assign_types:
        if assign_type == line:
            return True
    return False


def change_to_assignment_pg(path, class_name):
    if "1_" in path:
        return path.replace("1_", "2_")
    else:
        raise Exception("Something is wrong with file path")

def is_what_if_pg(path, class_name):
    file = path.replace("Examples/"+class_name+"/","")
    if file.startswith("1_"):
        return True
    else:
        return False

def get_learningsuite_assignment_pg(web, file, class_name):
    if web == "learningsuite":
        file = file.replace("Examples/"+class_name+"/1","Examples/"+class_name+"/2")
        return file
    else:
        raise Exception("Error: filename doesn't match: "+file)

def get_all_task_weights(class_task_weights):
    all_task_weights = []
    for class_name in class_task_weights:
        task_weights = class_task_weights[class_name]
        all_task_weights.extend(task_weights)
    return all_task_weights

def school_task_parsers():
    print("School Task Parser")
    default_yr = get_cur_year()
    class_input_files = {
        "cs312": "Examples/cs312/cs312_canvas_apr14.txt",
        "phil211": "Examples/phil211/phil211_canvas_apr14.txt",
        "cs404": "Examples/cs404/1_cs404_learningsuite_apr14.txt",
        "hist205": "Examples/hist205/1_hist205_learningsuite_apr14.txt",
        "swell102": "Examples/swell102/swell102_canvas_jun30.txt",
    }
    # class_task_weights = {
    #     "cs312": [("Projects", 45), ("Midterm", 30), ("Final", 15), ("Homework Assignments", 10), ("Assignments", 0),
    #               ("Practice", 0)],
    #     "phil211": [("Lectures", 1), ("In class Assignments", 1), ("Quizzes", 1), ("Assignments", 1)],
    #     "cs404": [("Quizzes", 20), ("Reading Summaries", 4), ("Analyses", 10), ("Group Presentation", 20),
    #               ("Exams", 45), ("Attendance/Participation", 25)],
    #     "hist205": [("Assignments", 100)],
    #     "swell102": [("Assignments", 0),("Discussions", 0),("Quizzes", 0),("Final Exam", 0),("Checklist Quiz", 0)]
    # }
    completed_classes = get_all_completed_classes()

    for class_name in class_input_files:
        if class_name not in completed_classes:
            print("School Task Parser: "+class_name)
            text_file = class_input_files[class_name]
            lines = line_getter(text_file)
            all_assign_list = canvas_or_learningsuite(lines, text_file, class_name)
            print("parser finished")
            print("starting database insert")
            add_all_assign_to_tables(all_assign_list, class_name)
            print("Database inserts finished")
        # else:
        #     print(f"not including {class_name}")



def insert_assignment_related_tables(task_name, task_datetime):
    requests_list = [
        make_execute_request(
            """
            INSERT OR IGNORE INTO tasks (name, due)
            VALUES (?, ?)
            """,
            [task_name, task_datetime.isoformat()],
        ),
        make_execute_request(
            """
            INSERT OR IGNORE INTO once_tasks (name)
            VALUES (?)
            """,
            [task_name],
        ),
        make_execute_request(
            """
            INSERT OR IGNORE INTO importance_tasks
            (name, importance)
            VALUES (?, ?)
            """,
            [task_name, "9"],
        ),
        make_execute_request(
            """
            INSERT OR IGNORE INTO task_locations
            (name, location)
            VALUES (?, ?)
            """,
            [task_name, "computer"],
        ),
    ]

    execute_pipeline(requests_list)

def add_all_assign_to_tables(all_assign_list, class_name):
    class_yrs = {
        "cs312": "2026",
        "phil211": "2026",
        "cs404": "2026",
        "hist205": "2026",
        "swell102": "2026",
    }

    class_year = class_yrs[class_name]

    # One database request for all completed task names.
    completed_rows = fetch_all(
        "SELECT name FROM completed_tasks"
    )
    completed_names = {
        row["name"]
        for row in completed_rows
    }

    # One database request for all existing task names.
    task_rows = fetch_all(
        "SELECT name FROM tasks"
    )
    existing_names = {
        row["name"]
        for row in task_rows
    }

    pipeline_requests = []

    for school_task in all_assign_list:
        original_name = school_task[0]
        task_date = school_task[1]

        # Add the school_tasks insert to the pipeline.
        pipeline_requests.append(
            make_execute_request(
                """
                INSERT OR IGNORE INTO school_tasks
                    (name, due, assignment_type, score, class_type)
                VALUES (?, ?, ?, ?, ?)
                """,
                school_task,
            )
        )

        # Do not add a completed task back into active tables.
        if original_name in completed_names:
            continue

        task_name = original_name

        if task_name in existing_names:
            task_name = f"{task_name} {class_name}"

        task_datetime = date_to_datetime(
            task_date,
            class_year
        )

        pipeline_requests.extend([
            make_execute_request(
                """
                INSERT OR IGNORE INTO tasks (name, due)
                VALUES (?, ?)
                """,
                [
                    task_name,
                    task_datetime.isoformat(),
                ],
            ),
            make_execute_request(
                """
                INSERT OR IGNORE INTO once_tasks (name)
                VALUES (?)
                """,
                [task_name],
            ),
            make_execute_request(
                """
                INSERT OR IGNORE INTO importance_tasks
                    (name, importance)
                VALUES (?, ?)
                """,
                [task_name, "9"],
            ),
            make_execute_request(
                """
                INSERT OR IGNORE INTO task_locations
                    (name, location)
                VALUES (?, ?)
                """,
                [task_name, "computer"],
            ),
        ])

        # Prevent another imported assignment from using the same name.
        existing_names.add(task_name)

    if pipeline_requests:
        execute_pipeline(pipeline_requests)

def all_class_names(lines, class_names, class_name):
    i = 0
    while i < len(lines) - 2:
        class_names.append(class_name)
        i += 1
    return class_names

def datetime_due_list(due_list, default_yr):
    datetime_list = []
    for date in due_list:
        dt = date_to_datetime(date, default_yr)
        datetime_list.append(dt)
    return datetime_list

def all_tasks_filler(name_list, type_list, due_list, score_list, task_weights, class_names):
    all_tasks = []
    i = 0
    weight = None
    for name in name_list:
        assignment_type = type_list[i]
        class_name = class_names[i]
        if i < len(due_list):
            due = due_list[i]
        else:
            raise Exception("name: "+str(name))
        score = score_list[i]
        for task_weight in task_weights:
            weight_type = task_weight[0]
            if weight_type == assignment_type:
                weight = task_weight[1]
        if weight == None:
            raise Exception("Weight type not found")
        all_tasks.append([name, due, assignment_type, score, weight, class_name])
        i += 1
    #all_tasks.sort(key=lambda x: x[4],reverse=True)
    return all_tasks


