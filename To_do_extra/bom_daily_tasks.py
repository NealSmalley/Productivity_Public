from To_do_list.All_Cmds.Complete_cmds import complete_individual_task
from To_do_list.All_Cmds.Edit_task_cmds import rename_task
from To_do_list.All_Cmds.Undo_cmds import undo_complete_task
from To_do_list.db.Tables.Completed_Table import get_task_from_completed_tasks
from To_do_list.utils.Datetime_helper import get_tomorrow
from To_do_list.db.Tables.Bom_last_scripture_table import get_last_scripture, set_last_scripture
from To_do_list.db.Tables.Importance_Table import insert_importance
from To_do_list.db.Tables.Location_Table import insert_task_location
from To_do_list.db.Tables.Task_Table import edit_task_date


def update_daily_scripture_task():
    bom_dict ={
        "1 Nephi" : 22,
        "2 Nephi" : 33,
        "Jacob" : 7,
        "Enos" : 1,
        "Jarom" : 1,
        "Omni" : 1,
        "Words of Mormon" : 1,
        "Alma" : 63,
        "Helaman" : 16,
        "3 Nephi" : 30,
        "4 Nephi" : 1,
        "Mormon" : 9,
        "Ether" : 15,
        "Moroni" : 10
    }
    last_scripture = get_last_scripture()
    if get_task_from_completed_tasks(last_scripture) == None:
        return
    print(f"Last scripture from database: {last_scripture!r}")
    book, chp = last_scripture.split(":")
    print(f"Book: {book!r}, Chapter: {chp!r}")
    if int(chp) < bom_dict[book]:
        next_chp = int(chp) + 1
        new_scripture = book + ":" + str(next_chp)
    elif int(chp) >= bom_dict[book]:
        next_book = get_next_book(bom_dict, book)
        new_scripture = next_book + ":" + str(1)
    
    undo_complete_task(last_scripture)
    rename_task(last_scripture, new_scripture)
    insert_importance(new_scripture, str(2))
    insert_task_location(new_scripture, "computer")
    edit_task_date(new_scripture, get_tomorrow())
    set_last_scripture(new_scripture)
    complete_individual_task(new_scripture)
    print(f"New scripture: {new_scripture!r}")
    print(f"Saved scripture: {get_last_scripture()!r}")


def get_next_book(bom_dict, book):
    bom_book_list = list(bom_dict)
    i = bom_book_list.index(book)
    if i + 1 < len(bom_book_list):
        next_book = bom_book_list[i + 1]
        return next_book

if __name__ == "__main__":
    update_daily_scripture_task()