from datetime import timedelta
from pprint import pprint
import re
import sys
from pathlib import Path
from itertools import combinations
import copy

from To_do_list.db.Tables.Completed_Table import get_all_completed_names
from .late_grades import max_late_pts_possible_cs180, max_late_pts_possible_cs324, max_late_pts_possible_cs340


sys.path.append(str(Path(__file__).resolve().parent.parent))
from .cur_grades import current_grade
from .grades import all_classes, calculate_grade, assignment_dictionary, get_total_pts_per_group, get_weights
from To_do_list.utils.Datetime_helper import date_to_datetime, get_now, get_tomorrow

# python3 -m GradeCalculator.max_grade


def max_grade(assignment_name, class_name, assignment_dict):
    now = get_now()
    for each_assignment_name,assignment_info in assignment_dict.items():
        if assignment_name is not None and assignment_name == each_assignment_name:
            continue
        due = assignment_info["due"]
        dt = date_to_datetime(due, "2026")
        possible_points = assignment_info['pts_possible']
        group = assignment_info['group']
        if dt > now:
            assignment_info["pts_earned"] = possible_points
        if dt < now:
            if class_name == "cs180":
                assignment_info["pts_earned"] = max_late_pts_possible_cs180(dt, group, possible_points)
            if class_name == "cs340":
                assignment_info["pts_earned"] = max_late_pts_possible_cs340(dt, group, possible_points)
            if class_name == "cs393":
                assignment_info["pts_earned"] = possible_points
    return assignment_dict

def adding_class_name_to_assignments(class_name, cur_grades):
    today_and_tomorrow_dict = {}
    assignment_dict = assignment_dictionary(cur_grades)
    now = get_now()
    tomorrow_dt = get_tomorrow()
    for name,other_values in assignment_dict.items():
        due = other_values["due"]
        due_dt = date_to_datetime(due, "2026")
        #if ((due_dt.month == now.month) and (due_dt.year == now.year)) and (due_dt.day == now.day or due_dt.day == tomorrow_dt.day):
        time_difference = due_dt - now
        #timedelta(0) <= 
        if time_difference <= timedelta(days=7):
            today_and_tomorrow_dict[name] = {
                "class_name" : class_name, 
                "assignment_info" : assignment_dict[name]
            }
    return today_and_tomorrow_dict
            
def calculate_max_possible_grade(assignment_name, class_name, class_weights, assignment_dict):
    max_assignment_dict = max_grade(assignment_name, class_name, assignment_dict)
    weights = get_weights(class_weights)
    total_groups = get_total_pts_per_group(max_assignment_dict)
    max_final_grade = calculate_grade(total_groups, weights)
    if class_name == "cs324":
        max_final_grade = max_late_pts_possible_cs324(max_final_grade)
    return max_final_grade

def assignment_diffs(class_name, class_weights_path, time_period_assignments_dict, assignment_dict, max_final_grade):
    name_and_max_grade = {}
    for name, info in time_period_assignments_dict.items():
        if info["class_name"] is not class_name:
            continue
        old_info = assignment_dict[name].copy()
        assignment_dict[name]["pts_earned"] = 0
        max_grade_minus_assignment = calculate_max_possible_grade(name, class_name, class_weights_path, assignment_dict)
        assignment_dict[name] = old_info
        reset_max_grade = calculate_max_possible_grade(name, class_name, class_weights_path, assignment_dict)
        dif = max_final_grade - max_grade_minus_assignment
        name_and_max_grade[name] = (class_name, dif)
    return name_and_max_grade

def all_sorted_by_grade_impact_dictionaries():
    today_and_tomorrow_dict = {}
    class_and_max_grade = {}
    all_assignment_diffs = {}
    return [today_and_tomorrow_dict, class_and_max_grade, all_assignment_diffs]

def assignments_sorted_by_grade_impact(class_name, cur_grade_path, class_weights_path, required_data_types):
    [class_name_assignment_dict, class_and_max_grade, all_assignment_diffs] = required_data_types
    assignment_dict = assignment_dictionary(cur_grade_path)
    max_final_grade = calculate_max_possible_grade(None, class_name, class_weights_path, assignment_dict)
    class_and_max_grade[class_name] = max_final_grade
    #note: adding_class_name_to_assignments has an if statement for time constraints
    class_name_assignment_dict.update(adding_class_name_to_assignments(class_name, cur_grade_path))
    assignment_differences = assignment_diffs(class_name, class_weights_path, class_name_assignment_dict, assignment_dict, max_final_grade)
    all_assignment_diffs.update(assignment_differences)

def sort_greatest_to_least(all_assignment_diffs):
    sorted_dict = dict(sorted(all_assignment_diffs.items(), key=lambda item: item[1][1]))
    completed_names = get_all_completed_names()
    not_completed_sorted_dict = {}
    for name, val in sorted_dict.items():
        if name in completed_names:
            continue
        not_completed_sorted_dict[name] = val
    print_dict(not_completed_sorted_dict)

def print_dict(sorted_dict):
    for name, grade in sorted_dict.items():
        print(f"{name}: {grade}")

if __name__ == "__main__":
    #all_classes(current_grade, None)
    assignments_dict = all_classes(assignments_sorted_by_grade_impact, all_sorted_by_grade_impact_dictionaries())
    
    sort_greatest_to_least(assignments_dict[2])
    #less_assignments_path()

