import re

def backward_grade_calculator(total_score_list, all_tasks):
    total_points = total_points_counter(total_score_list)
    points_needed = points_needed_counter("A", total_points)
    final_task_list = final_task_list_filler(points_needed, all_tasks)
    return final_task_list

def total_points_counter(total_score_list):
    total_points = 0
    for score in total_score_list:
        total_points += score
    return total_points

def points_needed_counter(grade,total_points):
    if grade == "A":
        thres = .93
    else:
        raise Exception("must put in letter grade")
    points_needed = total_points * thres
    return points_needed

def final_task_list_filler(points_needed, all_tasks):
    task_list = []
    sum_points = 0
    i = 0
    while points_needed > sum_points:
        if i < len(all_tasks):
            points = all_tasks[i][3]
            if points != 0:
                sum_points += points
                name = all_tasks[i]
                task_list.append(name)
            i += 1
        else:
            break
    return task_list

if __name__ == "__main__":
    print()

#Projects for cs312 steps:
#print("\t screenshot photos of check requirements for baseline and core")