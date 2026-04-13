import re

#Contains helper function for to help the parser with canvas

def types_canvas(lines, task_weight_types):
    type_list = []
    i = 0
    while i < len(lines) - 2:
        line = lines[i]
        for task in task_weight_types:
            if line == task[0]:
                type_value = lines[i]
                type_list.append(type_value)
        i += 1
    return type_list

def names_canvas(lines, task_weight_types):
    name_list = []
    i = 0
    while i < len(lines)-2:
        line = lines[i]
        for task in task_weight_types:
            if line == task[0]:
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
                due_match = re.match(r"^(.*?\bby\b\s+\d{1,2}:\d{2}(?:am|pm))", due_line, re.IGNORECASE)
                if due_match:
                    due_date = due_match.group(1)
                    due_date_list.append(due_date)
                else:
                    if type == "Practice":
                        due_date_list.append("none")
                    else:
                        due_date_list.append("")
        i += 1
    return due_date_list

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