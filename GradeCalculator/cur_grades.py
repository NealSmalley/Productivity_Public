
from GradeCalculator.grades import calculate_grade, assignment_dictionary, get_total_pts_per_group, get_weights
from To_do_list.utils.Datetime_helper import date_to_datetime, get_now


def remove_future_assignments(assignment_dict):
    now = get_now()
    future_assignments = []
    for name,other_values in assignment_dict.items():
        due = other_values["due"]
        dt = date_to_datetime(due, "2026")
        if dt > now:
            future_assignments.append(name)
    for assignment in future_assignments:
        assignment_dict.pop(assignment)
    return assignment_dict

def calculate_cur_grade(cur_grades, class_weights):
    assignment_dict = assignment_dictionary(cur_grades)
    cur_assignment_dict = remove_future_assignments(assignment_dict)
    weights = get_weights(class_weights)
    total_groups = get_total_pts_per_group(cur_assignment_dict)
    # print_assignment_dict(cur_assignment_dict)
    cur_grade = calculate_grade(total_groups, weights)
    print("cur_grade:", cur_grade)

def current_grade(class_name, cur_grade_path, class_weights_path, required_data_types):
    print(class_name)
    calculate_cur_grade(cur_grade_path, class_weights_path)