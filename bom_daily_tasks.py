from All_Cmds.Complete_cmds import complete_individual_task
from All_Cmds.Rename import rename_task
from All_Cmds.Undo_complete import undo_complete_task
from Datetime_helper import get_tomorrow
from Tables.Bom_last_scripture_table import get_last_scripture, set_last_scripture
from Tables.Importance_Table import insert_importance
from Tables.Location_Table import insert_task_location
from Tables.Task_Table import edit_task_date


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
    book, chp = last_scripture.split(":")
    if int(chp) < bom_dict[book]:
        next_chp = int(chp) + 1
        new_scripture = book + ":" + str(next_chp)
        undo_complete_task(last_scripture)
        rename_task(last_scripture, new_scripture)
        insert_importance(new_scripture, str(2))
        insert_task_location(new_scripture, "computer")
        edit_task_date(new_scripture, get_tomorrow())
        set_last_scripture(new_scripture)
        complete_individual_task(new_scripture)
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
    else:
        raise Exception(f"something wrong with bom_dict[book]: {bom_dict[book]}")

def get_next_book(bom_dict, book):
    bom_book_list = list(bom_dict)
    i = bom_book_list.index(book)
    if i + 1 < len(bom_book_list):
        next_book = bom_book_list[i + 1]
        return next_book