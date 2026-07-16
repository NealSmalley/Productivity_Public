import re

#Contains helper function for to help the parser with canvas

def assign_types_canvas(lines, task_weight_types):
    assign_types = []
    i = 0
    while i < len(lines) - 2:
        line = lines[i]
        assign_type_matches_finder(task_weight_types, assign_types, line)
        i += 1
    return assign_types

def assign_type_matches_finder(task_weight_types, assign_types, line):
    for task in task_weight_types:
        if line == task[0]:
            type_value = line
            assign_types.append(type_value)

def names_canvas(lines, task_weight_types):
    name_list = []
    i = 0
    final_count = 0
    while i < len(lines)-2:
        line = lines[i]
        # This if statement is specifically cs312
        if line == "Final" and final_count == 0:
            final_count += 1
            i += 1
            continue
        else:
            for task in task_weight_types:
                task_type = task[0]
                if line == task_type:
                    name = lines[i-1]
                    name_list.append(name)
        i+=1
    return name_list

def due_canvas(lines, task_weight_types):
    due_date_list = []
    i = 0
    while i < len(lines) - 2:
        line = lines[i]
        for task in task_weight_types:
            if line == task[0]:
                due_line = lines[i + 1]
                due_line_second_attempt = lines[i + 2]
                due_match = re.match(r"^(.*?\bby\b\s+\d{1,2}:\d{2}(?:am|pm))", due_line, re.IGNORECASE)
                due_second_match_attempt = re.match(r"^(.*?\bby\b\s+\d{1,2}:\d{2}(?:am|pm))", due_line_second_attempt, re.IGNORECASE)
                if due_match:
                    due_date = due_match.group(1)
                    due_date_list.append(due_date)
                elif due_second_match_attempt:
                    due_date = due_second_match_attempt.group(1)
                    due_date_list.append(due_date)
                else:
                    midterm_count = 0
                    semesters_end = no_due_date(task, midterm_count)
                    due_date_list.append(semesters_end)
        i += 1
    return due_date_list

def no_due_date(task, midterm_count):
    #currently applies specifically to cs312 and ph211 and isn't very flexible
    semesters_end = "Apr 15 by 11:59pm"
    final_date = "Apr 21 by 3:00pm"
    midterm1_date = "Feb 9 by 8:00am"
    midterm2_date = "Mar 24 by 8:00am"

    if task[0] == "Practice" or task[0] == "Practice":
        return semesters_end
    elif task[0] == "Final":
        return final_date
    elif task[0] == "Midterm":
        if midterm_count == 0:
            return midterm1_date
        else:
            return midterm2_date
    elif task[0] == "Lectures":
            return "Mar 27 by 12:00am"
    else:
        raise Exception("task: "+str(task)+" task_name: "+str(task[0]))

def score_canvas(lines, task_weight_types):
    total_score_list = []
    i = 0
    while i < len(lines) - 2:
        line = lines[i]
        for task in task_weight_types:
            if line == task[0]:
                #first line check
                recursive_score(i,1,lines,total_score_list)
        i += 1
    return total_score_list

def recursive_score(i,incr, lines,total_score_list):
    score_line = lines[i + incr]
    score_match = re.search(r".*/\s*(\d+)", score_line)
    if score_match:
        score = int(score_match.group(1))
        total_score_list.append(score)
    elif incr > 4:
        raise Exception("incremented too high")
    else:
        recursive_score(i,incr+1, lines, total_score_list)