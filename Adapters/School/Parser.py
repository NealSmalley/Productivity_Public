from zoneinfo import ZoneInfo

from To_do_list.All_Cmds.Undo_cmds import undo_complete_task
from To_do_list.db.Tables.Importance_Table import insert_importance
from To_do_list.db.Tables.School_Table import update_score, update_class_type, update_due
from To_do_list.utils.Datetime_helper import get_now, get_someday
from pathlib import Path
from datetime import datetime

from To_do_list.db.Tables.Shared_Table_Functions import show_table
from To_do_list.db.Tables.Task_Table import get_task_from_task_table, get_task_from_task_table_no_error, edit_task_date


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
        print("file_date", file_date)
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
        print("most_recent_file: "+str(most_recent_file))
        names_and_assignments = get_name_and_assignment(most_recent_file)
        for assignment in names_and_assignments:
            print("assignment: "+str(assignment))
            name = assignment[0]
            score = assignment[1]
            date = assignment[2]

            dt = datetime.strptime(date, "%Y-%m-%d %H:%M:%S")
            dt_with_tz = dt.replace(tzinfo=ZoneInfo("America/Denver"))
            #print("dt: "+str(dt))
            print("name: "+str(name))
            #print("score: "+str(score))
            #print("date: "+str(date))
            if name == "HW 3 - fork\/exec":
                continue
            insert_importance(name, 2)
            # result = get_task_from_task_table_no_error(name)
            # if result == None:
            #     undo_complete_task(name)
            # print("result: "+str(result))
            # if get_task_from_task_table_no_error(name) is not None:
            #     # print("class_path.name: "+str(class_path.name))
            #     # insert_to_specific_rep_table(name, "once")
            #     # insert_new_task(name, dt)
            #     insert_importance(name, 2)
            #
            #     # insert_school_table([name, dt, "", score, class_path.name])
            #     # update_score(name, score)
            #     # update_class_type(name, class_path.name)
            #     update_due(name, date)
            print("dt_with_tz: "+str(dt_with_tz))
            edit_task_date(name, dt_with_tz)
            #
            # else:
            #     raise Exception(f"task name still not found {name}")








def school_task_parsers():
    print("School Task Parser")

    #canvas
    #get_canvas_assignments()
    #learningsuite
    ls_assignments()


if __name__ == '__main__':
    # show_table("tasks")
    # show_table("completed_tasks")
    school_task_parsers()
    # show_table("importance_tasks")


