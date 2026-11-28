import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from To_do_list.db.Tables.Completed_Table import get_all_completed_names
from To_do_list.db.Tables.Once_Table import get_all_once_tasks
from To_do_list.db.Tables.School_Table import get_all_school_task_names
from To_do_list.db.Tables.Micro_Task_Table import get_all_micro_and_main_task_names


all_completed = get_all_completed_names()
all_once = get_all_once_tasks()
all_school = get_all_school_task_names()
all_micro_and_main = get_all_micro_and_main_task_names()
all_micro = []
for micro_main in all_micro_and_main:
    all_micro.append(micro_main["micro_task_name"])
# for micro in all_micro:
#     print(f"micro: {micro}")

for name in all_completed:
    if name in all_once and name not in all_school and name not in all_micro:
        print(name)