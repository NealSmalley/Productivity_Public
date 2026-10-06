from datetime import datetime

from All_Cmds.Delete_cmds import delete_task
from All_Cmds.New_task_cmds import inserting_new_task, insert_to_specific_rep_table, insert_new_task
from Tables.Cur_Date_Table import get_cur_year
from Tables.Importance_Table import get_important_task, insert_importance, show_important_table, delete_important_task
from Tables.Location_Table import get_location_task, insert_task_location
from Tables.Micro_Task_Table import insert_micro_task_table, show_micro_task_table
from Tables.Task_Table import get_task_date_from_task_table, show_task_table


def input_all_tasks(file_name, proj_name):
    #delete_task("Read the preparation material: textbook Sections 1.9.1–1.9.2 and 12.6 and LLNL OpenMP Tutorial, and mandelbrot.c comments.\n")
    # print("Read the preparation material: textbook Sections 1.9.1–1.9.2 and 12.6, LLNL OpenMP Tutorial, and mandelbrot.c comments.\\n")
    # delete_important_task("Read the preparation material: textbook Sections 1.9.1–1.9.2 and 12.6, LLNL OpenMP Tutorial, and mandelbrot.c comments.\n")
    # show_micro_task_table()
    with open(file_name, "r") as file:
        lines = file.readlines()
    for line in lines:
        rep = "once"
        name_strip = line.strip()
        name = name_strip + "("+proj_name+")"
        main_name = proj_name.strip()
        print(f"name: {name}")
        print(f"main_name: {main_name}")
        date = get_task_date_from_task_table(main_name)
        dt = datetime.fromisoformat(date)
        yr = get_cur_year()
        insert_to_specific_rep_table(name, rep)
        insert_new_task(name, dt)
        importance_task = get_important_task(main_name)
        importance = importance_task["importance"]
        location_task = get_location_task(main_name)
        location = location_task["location"]
        print(f"importance: {importance}")
        print(f"location: {location}")
        insert_importance(name, int(importance.strip()))
        insert_task_location(name, location)
        insert_micro_task_table([name, main_name, date, yr])
    # show_important_table()

def delete_input_all_tasks(file_name, proj_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
    for line in lines:
        name_strip = line.strip()
        name = name_strip + "(" + proj_name + ")"
        #print("delete lines")
        # delete_line = line.replace("\n","\\n")
        #delete_line2 = line.strip()
        # print(delete_line)
        # print(delete_line2)
        # print(line)
        delete_task(name)
        #delete_task(delete_line)
        #delete_task(delete_line2)
        #delete_task(line)

#get all the lines from 11a_proj_tasks
#get main project task
#for each line make a new micro tasks


if __name__ == '__main__':
    eight_file_path = "/Examples/Learningsuite/cs324/projects/8_proj_tasks.txt"
    nine_a_file_path = "/Examples/Learningsuite/cs324/projects/9a_proj_tasks.txt"
    nine_b_file_path = "/Examples/Learningsuite/cs324/projects/9b_proj_tasks.txt"
    ten_file_path = "/Examples/Learningsuite/cs324/projects/10_proj_tasks.txt"
    eleven_a_file_path = "/Examples/Learningsuite/cs324/projects/11a_proj_tasks.txt"
    eleven_b_file_path = "/Examples/Learningsuite/cs324/projects/11b_proj_proxy_iomultiplex.txt"
    twelve_file_path = "/Users/nealsmalley/Desktop/Productivity/Examples/Learningsuite/cs324/projects/12_proj_proxy_iomultiplex.txt"

    eight_proj_name = "test_socket_lab"
    nine_a_proj_name = "test_http_hw"
    nine_b_proj_name = "test_concurrency_hw"
    ten_proj_name = "test_http_proxy_thread_lab"
    eleven_a_proj_name = "test_open_mp_hw"
    eleven_b_proj_name = "test_proxy_iomultiplex_hw"
    twelve_proj_name = "test_proxy_iomultiplex_lab"

    image_editor_name = "Image Editor - Convert to TypeScript"
    image_editor_path = "/Users/nealsmalley/Desktop/Productivity/Examples/Canvas/cs340/projects/Image_Editor.txt"

    shell_lab_1_name = "shell lab 1"
    shell_lab_1_path = "/Users/nealsmalley/Desktop/Productivity/Examples/Learningsuite/cs324/labs/shell_lab_1.txt"

    m03_curiosity_lab_name = "M03 Curiosity Lab — Earthquakes: The Feed Is Not the Earth (old date: Sep 26 by 12:00am)"
    m03_curiosity_lab_path = "/Users/nealsmalley/Desktop/Productivity/Examples/Canvas/cs180/projects/M03_Curiosity_Lab.txt"

    proj_milestone_1_name = "Project Milestone 1 - Tweeter Web UI Cleanup"
    proj_milestone_1_path = "/Users/nealsmalley/Desktop/Productivity/Examples/Canvas/cs340/projects/Mile_Stone_1.txt"

    observer_exercise_name = "Observer Exercise"
    observer_exercise_path = "/Users/nealsmalley/Desktop/Productivity/Examples/Canvas/cs340/projects/observer_exercise.txt"

    hw4_cs324_name = "HW 4 - Signals"
    hw4_cs324_path = "/Users/nealsmalley/Desktop/Productivity/Examples/Learningsuite/cs324/homework/hw4_tasks.txt"

    # delete project tasks
    # delete_input_all_tasks(twelve_file_path, twelve_proj_name)

    #input_all_tasks(eight_file_path, eight_proj_name)
    input_all_tasks(hw4_cs324_path, hw4_cs324_name)


