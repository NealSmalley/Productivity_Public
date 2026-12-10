from GradeCalculator.grades import assignment_dictionary, get_paths_list
from To_do_list.All_Cmds.New_task_cmds import inserting_new_task, new_task_inserts
from To_do_list.db.Tables.Completed_Table import get_all_completed_names_and_dates
from To_do_list.db.Tables.Cur_Date_Table import get_cur_year
from To_do_list.db.Tables.Importance_Table import insert_importance
from To_do_list.db.Tables.Location_Table import insert_task_location
from To_do_list.db.Tables.Task_Table import edit_task_due, get_all_tasks_names_and_dates
from To_do_list.utils.Datetime_helper import date_to_datetime

# python3 -m School_Input.get_assignment_info

def all_classes(class_operation):
    paths_list = get_paths_list()
    all_missing_names = []
    for paths in paths_list:
        cur_grade_path = paths["cur_grade_path"]
        missing_names = class_operation(cur_grade_path)
        all_missing_names.extend(missing_names)
    # print("All missing names:")
    # for name in all_missing_names:
    #     print(name)

def find_missing_assignments(cur_grade_path):
    assignment_dict = assignment_dictionary(cur_grade_path)
    all_missing_names = []
    existing_name_and_dates = {}
    existing_task_name_and_dates = get_all_tasks_names_and_dates()
    existing_completed_name_and_dates = get_all_completed_names_and_dates()
    existing_name_and_dates.update(existing_task_name_and_dates)
    existing_name_and_dates.update(existing_completed_name_and_dates)
    for name,values in assignment_dict.items():
        if name not in existing_name_and_dates:
            due = values["due"]
            yr = get_cur_year()
            print(f"name: {name}, due: {due}, yr: {yr}")
            new_task_inserts("once", name, due, yr, "2", "computer")
            all_missing_names.append(name)
    return all_missing_names

def find_incorrect_date_assignments(cur_grade_path):
    assignment_dict = assignment_dictionary(cur_grade_path)
    all_incorrect_dates = []
    existing_name_and_dates = get_all_tasks_names_and_dates()
    for name,values in assignment_dict.items():
        if name in existing_name_and_dates:
            due = str(date_to_datetime(values["due"], get_cur_year()))
            existing_due = existing_name_and_dates[name]
            if due != existing_due:
                print(f"name: {name}, due: {due} and existing_due: {existing_due}")
                all_incorrect_dates.append({"name":name, "due":due, "existing_due":existing_due})
                edit_task_due(name, due)
    return all_incorrect_dates


    
if __name__ == "__main__":
    all_classes(find_incorrect_date_assignments)


