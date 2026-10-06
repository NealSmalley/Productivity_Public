from All_Cmds.New_task_cmds import insert_to_specific_rep_table, insert_new_task
from Parser_canvas import assign_types_canvas, names_canvas, due_canvas, score_canvas, assign_type_matches_finder
from Parser_learningsuite import types_learningsuite, names_learningsuite, score_learningsuite, due_learningsuite, line_getter
from Tables.Completed_Classes_Table import get_all_completed_classes
from Tables.Completed_Table import get_task_from_completed_tasks
from Tables.Cur_Date_Table import get_cur_year
from Tables.Importance_Table import insert_importance
from Tables.Location_Table import add_location, insert_task_location
from Tables.Once_Table import insert_once_task, insert_school_assignment_into_once_task
from Tables.School_Table import create_school_table, insert_school_table, update_score, update_class_type
from Datetime_helper import date_to_datetime, date_to_datetime_each, get_now, get_someday
import os
from pathlib import Path
from datetime import datetime

from Tables.Task_Table import insert_task_table, insert_school_assignment_into_task_table, get_task_from_task_table, \
    get_task_from_task_table_no_error
import re

from classes_parser_helper import get_class_file_paths, get_class_info
from turso_http import make_execute_request, execute_pipeline, fetch_all




def get_folders(folder_path):
    folder_paths = []
    for item in folder_path.iterdir():
        if item.is_dir():
            folder_paths.append(item)
    return folder_paths

def exclude_completed_folder(folder_paths_with_completed):
    folder_paths = []
    for path in folder_paths_with_completed:
        if "completed" not in str(path):
            folder_paths.append(path)
    return folder_paths

def get_ls_class_folders():
    ls_folder_path = Path("/Users/nealsmalley/Desktop/Productivity/Examples/Learningsuite")
    folder_paths_with_completed = get_folders(ls_folder_path)
    folder_paths = exclude_completed_folder(folder_paths_with_completed)
    return folder_paths

def get_most_recent_txt_files(folder_paths):
    class_and_most_recent_files = {}
    for folder_path in folder_paths:
        text_files = get_files(folder_path)
        most_recent_files = get_most_recent(text_files)
        class_and_most_recent_files[folder_path] = most_recent_files
    return class_and_most_recent_files

def get_grade_files(text_files, keyword):
    grade_files = []
    for file in text_files:
        if keyword in file.name:
            grade_files.append(file)
    return grade_files

def get_assignments_files(text_files, keyword):
    assignment_files = []
    for file in text_files:
        if keyword in file.name:
            assignment_files.append(file)
    return assignment_files

def get_most_recent(text_files):
    now = get_now()
    most_recent_date = get_someday()
    most_recent_file = ""
    for file in text_files:
        file_date = file.name.replace(".txt","")
        dt = datetime.strptime(file_date, "%b%d")
        dt = dt.replace(tzinfo=now.tzinfo)
        if abs(dt - now) < abs(most_recent_date - now):
            most_recent_date = dt
            most_recent_file = file
    return most_recent_file

def get_files(folder):
    text_files = []
    for text_file in folder.iterdir():
        if text_file.is_file():
            text_files.append(text_file)
    return text_files

def get_assignment_file(class_path):
    folder_paths = get_folders(class_path)
    assignment_folder_path = ""
    for folder_path in folder_paths:
        print("folder path: ", folder_path.name)
        if "assignments" == str(folder_path.name):
            assignment_folder_path = folder_path
    files = get_files(assignment_folder_path)
    return files

def get_names(path):
    lines = path.read_text().splitlines()
    task_names = []
    for line in lines:
        if len(line) > 5:
            task_names.append(line.strip())
    return task_names

def get_name_and_assignment(path):
    lines = path.read_text().splitlines()
    name_and_due = []
    for line in lines:
        name_and_due.append(list(map(str.strip, line.split("|"))))
    return name_and_due



def ls_assignments():
    class_folder_paths = get_ls_class_folders()
    print("class_folder_paths: "+str(class_folder_paths))
    for class_path in class_folder_paths:
        file = get_assignment_file(class_path)
        print("file: "+str(file))
        most_recent_file = get_most_recent(file)
        names_and_assignments = get_name_and_assignment(most_recent_file)
        for assignment in names_and_assignments:
            name = assignment[0]
            score = assignment[1]
            date = assignment[2]

            dt = datetime.strptime(date, "%Y-%m-%d %H:%M:%S")
            print("name: "+str(name))
            # print("score: "+str(score))
            # print("date: "+str(date))
            # print("class_path.name: "+str(class_path.name))
            # insert_to_specific_rep_table(name, "once")
            # insert_new_task(name, dt)
            # insert_importance(name, 2)
            # insert_school_table([name, dt, "", score, class_path.name])
            update_score(name, score)
            update_class_type(name, class_path.name)







def school_task_parsers():
    print("School Task Parser")

    #canvas
    #get_canvas_assignments()
    #learningsuite
    ls_assignments()


if __name__ == '__main__':
    school_task_parsers()

