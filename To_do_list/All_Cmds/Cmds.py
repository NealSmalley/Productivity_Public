from Rewards.happy_face_reward import random_reward
from To_do_extra.bom_daily_tasks import update_daily_scripture_task

from .Complete_cmds import cmd_completed_classes, cmd_done_task, cmd_multi_complete_task
from .Delete_cmds import cmd_multi_delete_task
from .Edit_task_cmds import before,edit_date, edit_repeating, rename_task
from .Help_cmds import get_help_cmd_list
from ..utils.Helper_display import print_indented_list
from .New_task_cmds import cmd_multi_new_micro_task, get_main_task_detail, new_micro_task_inserts, new_task_inserts
from .Show_cmds import input_show, input_show_table_cmd, show_location, show_missing_ingredients
from .Undo_cmds import undo_complete_task
from ..utils.Datetime_helper import date_to_datetime
from ..Help import input_descriptions_cmd, input_complete_cmds, input_delete_cmds, input_new_cmds, \
    input_edit_cmds, input_display_cmds, input_information_cmds, input_other_cmds, input_all_cmds
from ..db.Tables.Cur_Date_Table import get_cur_year
from ..db.Tables.Event_Table import edit_event_time_before, insert_event
from ..db.Tables.Food_Simplifier_Table import insert_simple_food
from ..db.Tables.Food_Table import insert_food
from ..db.Tables.Importance_Table import edit_importance_task, get_important_task
from ..db.Tables.Location_Table import get_tasks_by_location, get_location_task
from ..db.Tables.Manual_Sorted_Table import drop_manual_sorted_table
from ..db.Tables.Notes_Table import insert_note
from ..db.Tables.Recipes_Table import insert_recipe
from ..db.Tables.School_Table import insert_school_table
from ..db.Tables.Shared_Table_Functions import indented_rows
from ..db.Tables.Task_Table import get_task_date_from_task_table
from Food.barcode.barcode_scanner import food_list_maker, food_simplifier
from ..Inputs import get_input_with_timeout
from abc import ABC, abstractmethod

class Execute(ABC):
    def run(self, cmd, cmd_type_input):
        cmd_type = cmd[cmd_type_input]
        cmd_types_and_functions = self.get_cmd_types_and_functions(cmd)
        if cmd_type not in cmd_types_and_functions:
            raise ValueError(f"Invalid command type: {cmd_type} in {cmd_types_and_functions}")
        func = cmd_types_and_functions[cmd_type]
        print(f"func: {func}")
        func()
        self.after_cmd()

    @abstractmethod
    def get_cmd_types_and_functions(self, cmd):
        pass

    def after_cmd(self):
        pass

class Execute_Complete(Execute):
    def get_cmd_types_and_functions(self, cmd):
        return {
            "complete multi": lambda: cmd_multi_complete_task(cmd["names"]),
            "complete": lambda: cmd_multi_complete_task(cmd["names"]),
            "completed class": lambda: cmd_completed_classes(cmd["names"]),
            "done": lambda: cmd_done_task()
        }
    def after_cmd(self):
        random_reward()
    #     update_daily_scripture_task()
        
class Execute_New(Execute):
    def get_cmd_types_and_functions(self, cmd):
            return {
            "new": lambda: new_task_inserts(
                        cmd["rep"], 
                        cmd["name"], 
                        cmd["date"], 
                        cmd["yr"], 
                        cmd["importance"], 
                        cmd["location"]
                        ),
            "micro": lambda: cmd_multi_new_micro_task(
                        cmd["rep"], 
                        cmd["names"], 
                        cmd["date"], 
                        cmd["yr"], 
                        get_main_task_detail(get_important_task, cmd["name"], "importance"), 
                        get_main_task_detail(get_location_task, cmd["name"], "location"), 
                        cmd["name"]
                    ),
            "school": lambda: insert_school_table(
                        [
                            cmd["name"], 
                            date_to_datetime(cmd["due"], get_cur_year()),
                            cmd["assignment_type"], 
                            cmd["score"], 
                            cmd["weight"], 
                            cmd["class_type"]
                        ]
                    ),
            "food": lambda: insert_food(cmd["name"], "Dec 31 by 11:59pm", "9999"),
            "note": lambda: insert_note(cmd["name"], cmd["note"]),
            "event": lambda: insert_event(cmd["name"], get_task_date_from_task_table(cmd["name"]), cmd["names"][0]),
            "simple food": lambda: insert_simple_food(cmd["name"]),
            "recipe": lambda: insert_recipe(cmd["name"], cmd["ingredients"])
        }

class Execute_Show(Execute):
    def get_cmd_types_and_functions(self, cmd):
        return {
        "show": lambda: input_show(cmd["names"]),
        "show recipes ingredients": lambda: print("show recipes ingredients is under construction"),
        "show location": lambda: show_location(cmd, get_tasks_by_location, indented_rows),
        "show missing ingredients": lambda: show_missing_ingredients(cmd["recipes"])
    }

class Execute_Edit(Execute):
    def get_cmd_types_and_functions(self, cmd):
        return {
        "rename": lambda: rename_task(cmd["name"], cmd["new_name"]),
        "date": lambda: edit_date(cmd["names"], cmd["date"], cmd["yr"]),
        "importance": lambda: edit_importance_task(cmd["name"], cmd["importance"]),
        "repeating": lambda:  edit_repeating(cmd["name"], cmd["repeating"]),
        "before": lambda: before(cmd),
        "before_time": lambda: edit_event_time_before(cmd["names"], cmd["before_time"])
    }

class Execute_Delete(Execute):
    def get_cmd_types_and_functions(self, cmd):
        return {
        "delete": lambda:cmd_multi_delete_task(cmd["names"])
    }
        
class Execute_Undo(Execute):
    def get_cmd_types_and_functions(self, cmd):
        return {
        "complete": lambda: undo_complete_task(cmd["names"])
    }

class Execute_Help(Execute):            
    def get_cmd_types_and_functions(self, cmd):
        return {
        "help": lambda: print_indented_list(get_help_cmd_list()),
        "help: show": lambda: input_show_table_cmd(),
        "help: descriptions": lambda: input_descriptions_cmd(),
        "help: complete": lambda: input_complete_cmds(),
        "help: delete": lambda: input_delete_cmds(),
        "help: new": lambda: input_new_cmds(),
        "help: edit": lambda: input_edit_cmds(),
        "help: display": lambda: input_display_cmds(),
        "help: information": lambda: input_information_cmds(),
        "help: other" : lambda: input_other_cmds(),
        "help: all" : lambda: input_all_cmds(),
    }

    # def after_cmd():
    #     cmd = get_input_with_timeout(600)
    #     Execute_Cmds.run()

class Execute_Update(Execute):
    def get_cmd_types_and_functions(self, cmd):
        return {
        "update barcodes": lambda: food_simplifier(food_list_maker()),
        "update manual sort": lambda: drop_manual_sorted_table()
    }

class Execute_Others(Execute):
    def get_cmd_types_and_functions(self, cmd):
        return {
        "begin_again": lambda: print("begin again needs to be rebuilt"),
        "clear": lambda: clear_screen(),
        "restart": lambda: restart(),
        "hide location": lambda: print("hide location is still under construction")
    }

class Execute_Cmds(Execute):
    def get_cmd_types_and_functions(self, cmd):
        print(f"cmd: {cmd}")
        return {
        "complete": lambda: Execute_Complete().run(cmd, "cmd_type"),
        "done": lambda: Execute_Complete().run(cmd, "cmd_type"),
        "new": lambda: Execute_New().run(cmd, "cmd_type_child"),
        "edit": lambda: Execute_Edit().run(cmd, "cmd_type_child"),
        "rename": lambda: Execute_Edit().run(cmd, "cmd_type"),
        "delete": lambda: Execute_Delete().run(cmd, "cmd_type"),
        "show": lambda: Execute_Show().run(cmd, "cmd_type"),
        "undo": lambda: Execute_Undo().run(cmd, "cmd_type_child"),
        "help": lambda: Execute_Help().run(cmd, "cmd_type"),
        "update": lambda: Execute_Update().run(cmd, "cmd_type"),
    }



