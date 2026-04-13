from Parser_canvas import types_canvas, names_canvas, due_canvas, score_canvas
from Parser_learningsuite import types_learningsuite, names_learningsuite, score_learningsuite, due_learningsuite


def parsers(lines, task_weights_types, website_type, assignments_page, class_type):
    if website_type == "canvas":
        type_list = types_canvas(lines, task_weights_types)
        name_list = names_canvas(lines, task_weights_types)
        due_list = due_canvas(lines, task_weights_types)
        score_list = score_canvas(lines, task_weights_types)
    elif website_type == "learningsuite":
        type_list = types_learningsuite(lines, task_weights_types)
        name_list = names_learningsuite(lines, task_weights_types)
        score_list = score_learningsuite(lines)
        due_list = due_learningsuite(assignments_page)
        if type_list == [] or name_list == [] or score_list == [] or due_list == []:
            raise Exception("one of lists didn't fill correctly")
    else:
        raise Exception("Invalid website type: "+str(website_type))

    all_tasks = all_tasks_filler(name_list, type_list, due_list, score_list, task_weights_types, class_type)
    return all_tasks
    #task_list = backward_grade_calculator(score_list, all_tasks)


    # for task in priority_list:
    #     if task[1][2] == "":
    #         print(f"\033[91m{task}\033[0m")
    #     else:
    #         print(f"{task}")
    return priority_list


def all_tasks_filler(name_list, type_list, due_list, score_list, task_weights, class_type):
    all_tasks = []
    i = 0
    weight = None
    for name in name_list:
        type = type_list[i]
        if i < len(due_list):
            due = due_list[i]
        else:
            due = ""
        score = score_list[i]
        for task_weight in task_weights:
            weight_type = task_weight[0]
            if weight_type == type:
                weight = task_weight[1]
        if weight == None:
            raise Exception("Weight type not found")
        all_tasks.append([name, type, due, score, weight, class_type])
        i += 1
    all_tasks.sort(key=lambda x: x[4],reverse=True)
    return all_tasks


