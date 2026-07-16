# from InProgress.gradeCalculator import (line_getter,
#                                         types_learningsuite,
#                                         names_learningsuite,
#                                         due_learningsuite,
#                                         score_learningsuite,
#                                         all_tasks_filler)
# from InProgress.icalendarToday import inputs
from Tables.Event_Table import drop_events_table

if __name__ == '__main__':
    # combo_tasks = inputs()
    # lines_hist205 = line_getter("Examples/hist205/1_hist205_learningsuite.txt")
    # lines_cs312 = line_getter("Examples/cs312/cs312_canvas.txt")
    # lines_phil211 = line_getter("Examples/phil211/phil211_canvas.txt")
    # lines_cs404 = line_getter("Examples/cs404/1_cs404_learningsuite.txt")
    # lines_cs324 = line_getter("Examples/cs324/1_cs324_learningsuite.txt")
    task_weights_hist205 = [("Assignments", 100)]
    task_weights_cs312 = [("Projects", 45), ("Midterm", 30), ("Final", 15), ("Homework Assignments", 10),("Assignments", 0), ("Practice", 0)]
    task_weights_phil211 = [("Lectures", 1), ("In class Assignments", 1), ("Quizzes", 1), ("Assignments", 1)]
    task_weights_cs404 = [("Quizzes", 20), ("Reading Summaries", 4), ("Analyses", 10), ("Group Presentation", 20),("Exams", 45), ("Attendance", 25)]
    task_weights_cs324 = [("Homework", 25), ("Labs", 35), ("Reading Quizzes", 5), ("Exams", 35), ("Extra Credit", 1.5)]

    #task_type_list_hist205 = ["Assignments"]

    # name_list_hist205 = names_learningsuite(lines_hist205, task_weights_hist205)
    # name_list_cs312 = names_learningsuite(lines_cs312, task_weights_cs312)
    # name_list_phil211 = names_learningsuite(lines_phil211, task_weights_phil211)
    # name_list_cs404 = names_learningsuite(lines_cs404, task_weights_cs404)
    # name_list_cs324 = names_learningsuite(lines_cs324, task_weights_cs324)
    # combo_name_list = name_list_hist205+name_list_cs312+name_list_phil211+name_list_cs404+name_list_cs324

    # less_important_list = set()
    # print("combo_tasks:", combo_tasks)
    # print("name_list:", combo_name_list)
    # for task in combo_tasks:
    #     for name in combo_name_list:
    #         if name in task:
    #             print("task: ",task)
    #         else:
    #             less_important_list.add(task)
    # print("less_important_list: ", less_important_list)
    # for lesser in less_important_list:
    #     print("lesser: ", lesser)
                #todoist_task_maker(task, none)

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
