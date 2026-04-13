
def line_getter(class_file_raw):
    with open(class_file_raw,"r") as f:
        text = f.read()
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines

def types_learningsuite(lines, task_weights_types):
    type_list = []
    cur_type = ""
    for line in lines:
        match_found = False
        for task in task_weights_types:
            if task[0] == line:
                match_found = True
                cur_type = task[0]
        if match_found:
            continue
        elif line[0].isalpha():
            type_list.append(cur_type)
    return type_list

def names_learningsuite(lines, task_weights_types):
    name_list = []
    for line in lines:
        match_found = False
        for task in task_weights_types:
            if task[0] == line:
                match_found = True
        if match_found:
            continue
        elif line[0].isalpha():
            name_list.append(line)
    return name_list

def score_learningsuite(lines):
    score_list = []
    for i in range(len(lines)):
        if "/" == lines[i]:
            score = lines[i+1]
            if score.startswith("+"):
                score = lines[i+2]
            score_list.append(float(score))
    return score_list

def due_learningsuite(assignments_page):
    lines = line_getter(assignments_page)
    months = ["Jan ", "Feb ", "Mar ", "Apr ", "May ", "Jun ", "Jul ", "Aug ", "Sep ", "Oct ", "Nov ", "Dec "]
    due_dates = []
    for line in lines:
        for month in months:
            if line.startswith(month):
                due_dates.append(line)
    return due_dates