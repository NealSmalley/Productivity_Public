import re

from To_do_list.All_Cmds.Undo_cmds import undo_complete_task
from To_do_list.db.Tables.Completed_Table import get_all_completed_names
from To_do_list.db.Tables.Importance_Table import get_all_importance_names, edit_importance_task_name, show_important_table, \
    get_important_task_no_error, delete_important_task
from To_do_list.db.Tables.Micro_Task_Table import edit_main_task_name, get_all_micro_and_main_task_names, edit_micro_task_name
from To_do_list.db.Tables.Task_Table import get_all_tasks, edit_task_name
from To_do_list.db.turso_http import execute

def create_note_task_table():
    execute(
        """
            CREATE TABLE IF NOT EXISTS note_tasks (
                task_note TEXT,
                task_name TEXT,
                UNIQUE(task_note)
            )
        """,
    )

def insert_note_task(task_note, task_name):
    execute(
        """
        INSERT OR IGNORE INTO note_tasks (
            task_note,
            task_name
        )
        VALUES (?, ?)
        """,
        (task_note, task_name),
    )

def remove_old_date_and_more_to_note():
    tasks = get_all_tasks()
    completed_tasks = get_all_completed_names()
    importance_names = get_all_importance_names()
    all_micros = get_all_micro_and_main_task_names()
    print("all_micros:")
    for micro in all_micros:
        name = micro["micro_task_name"]
        print("micro_task_name:"+str(micro["micro_task_name"]))
        match = re.search(
                r" \(old date: ([A-Z][a-z]{2}) (\d{2}) by (\d{1,2}:\d{2}[ap]m)\)",
                name
            )
        if match:
            shortened_name = name.replace(match.group(), "").strip()
            print("shortened_name:"+str(shortened_name))
            edit_micro_task_name(name, shortened_name)

    # for name in completed_tasks:
    #     match = re.search(
    #         r"\(old date: ([A-Z][a-z]{2}) (\d{2}) by (\d{1,2}:\d{2}[ap]m)\)",
    #         name
    #     )
    #     if match:
    #         undo_complete_task(name)
    #         tasks.append(name)
    #
    # for name in importance_names:
    #     match = re.search(
    #         r"\(old date: ([A-Z][a-z]{2}) (\d{2}) by (\d{1,2}:\d{2}[ap]m)\)",
    #         name
    #     )
    #     if match:
    #         shortened_name = name.replace(match.group(), "").strip()
    #         print("name:" +str(name))
    #         print("shortened_name:" +str(shortened_name))
    #         if get_important_task_no_error(shortened_name) is None:
    #             edit_importance_task_name(name, shortened_name)
    #         else:
    #             delete_important_task(name)
    #
    # for name in tasks:
    #     match = re.search(
    #         r"\(old date: ([A-Z][a-z]{2}) (\d{2}) by (\d{1,2}:\d{2}[ap]m)\)",
    #         name
    #     )
    #     if match:
    #         print("name:", name)
    #         # print("match:",match.group())
    #         shortened_name = name.replace(match.group(), "").strip()
    #         print("shortened_name:",shortened_name)
    #         edit_task_name(name, shortened_name)
    #         edit_main_task_name(name, shortened_name)
    #         insert_note_task(match.group(), shortened_name)

def edit_main_name_for_micro_tasks():
    all_micros = get_all_micro_and_main_task_names()
    print("all_micros:")
    for micro in all_micros:
        main_name = micro["main_task_name"]
        stripped_main_name = main_name.strip()
        print("stripped_main_name:"+str(stripped_main_name))
        edit_main_task_name(main_name, stripped_main_name)


#end 2nd wednesday work session
#start 2nd wednesday work session

if __name__ == '__main__':
    # create_note_task_table()
    # show_important_table()
    #remove_old_date_and_more_to_note()
    edit_main_name_for_micro_tasks()
