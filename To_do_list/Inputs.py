import select
import sys
import csv
from abc import ABC, abstractmethod

from To_do_list.utils.Helper_cmds import starts_with_either_cmd
from To_do_list.utils.Helper_input import cmd_date_yr, cmd_repetition


class Options(ABC):
    def run(self, cmd):
        commands_templates = self.get_commands_templates()
        normal_and_shrt = self.get_cmd_and_shortcuts()
        cmd_type = self.find_cmd_type(cmd, commands_templates, normal_and_shrt)
        cmd_multi_params = self.remove_cmd_type(cmd_type, cmd, normal_and_shrt)
        all_params = self.multi_param(cmd_type, cmd_multi_params.strip())
        init_dict_params = self.get_init_dict_params(cmd_type, all_params, commands_templates)
        dict_params = self.create_dict_params(all_params, commands_templates, init_dict_params)
        return dict_params
    
    @abstractmethod
    def get_commands_templates():
        pass
    @abstractmethod
    def get_cmd_and_shortcuts():
        pass
    def find_cmd_type(self, cmd, commands, normal_and_shrt):
        for command_type, _ in commands.items():
            shortcut = normal_and_shrt[command_type]
            print(f"command_type: {command_type}")
            print(f"shortcut: {shortcut}")
            if starts_with_either_cmd(cmd, command_type, shortcut):
                cmd_type = command_type.replace(":", "")
                return cmd_type
        raise Exception(f"cmd_type not found. Here is the cmd: {cmd}")
    def remove_cmd_type(self, cmd_type, cmd, normal_and_shrt):
        print(f"cmd_type: {cmd_type}")
        cmd_type_shrt = normal_and_shrt[cmd_type+":"]
        print(f"cmd_type_shrt: {cmd_type_shrt}")
        if cmd.startswith(cmd_type+":"):
            cmd = cmd.replace(cmd_type+":", "",1)
        elif cmd.startswith(cmd_type_shrt):
            cmd = cmd.replace(cmd_type_shrt, "",1)
        else:
            raise Exception(f"cmd_type not found at start: {cmd}")
        return cmd
    def multi_param(self, cmd_type, params):
        print(f"params: {params}")
        all_params = [cmd_type]
        if "," in params:
            for param in next(csv.reader([params])):
                all_params.append(param.strip())
        else:
            all_params.append(params.strip())
        return all_params
    def create_dict_params(self, all_params, commands_template, dict_params):
        cmd_type = all_params[0]
        print(f"dict_params: {dict_params}")
        template = commands_template[cmd_type+":"]
        other_params = all_params[len(dict_params["names"])+1:]
        print(f"other_params: {other_params}")
        print(f"template: {template}")
        if template:
            for i,attribute in enumerate(template):
                if i < len(other_params) and other_params[i] is not None:
                    dict_params[attribute] = other_params[i]
                else:
                    dict_params[attribute] = None
                print(f"dict_params1: {dict_params}")
                dict_params = self.rep_translator(dict_params, attribute)
                dict_params = self.date_yr_translator(dict_params)
        return dict_params

    def rep_translator(self, dict_params, attribute):
        if "rep" in dict_params:
            print(f"dict_params['rep'] {dict_params["rep"]}")
            std = cmd_repetition(dict_params["rep"])
            dict_params[attribute] = std
        return dict_params
            
    def date_yr_translator(self, dict_params):
        if "date" and "yr" in dict_params:
            date, yr = cmd_date_yr(dict_params["date"], dict_params["yr"], dict_params["names"])
            dict_params["date"] = date
            dict_params["yr"] = yr
        return dict_params
    
    def get_init_dict_params(self, cmd_type, all_params, commands_templates):
        init_dict_params = {"cmd_type" : cmd_type, "names": all_params[1:]}
        return init_dict_params

class Complete_Options(Options):
    def get_commands_templates(self):
        commands_templates = {
                "complete:": [],
                "completed class:": [],
                "done":[]
            }
        return commands_templates
    def get_cmd_and_shortcuts(self):
        complete_cmd_std_shrt = {
            "complete:": "c ",
            "complete multi:": "cm ",
            "done": "do ",
            "completed class:": "cc ",
        }
        return complete_cmd_std_shrt
    
class New_Options(Options):
    def get_commands_templates(self):
            commands_templates = {
                    "new school:": ["due", "assignment_type", "score", "weight", "class_type"],
                    #name is main_name in this case
                    "new micro:": ["name", "date", "yr", "rep"],
                    "new:": ["date", "yr", "importance", "location", "rep"],
                    "new start time:": ["date", "yr"],
                    "new note:": ["note"],
                    "new location:": ["location"],
                    "new importance:": ["importance"],
                    "new recipe:": ["ingredients"],
                    "new habit:": [],
                    "new food:": [],
                    "new event:": [],
                    "new simple food:": [],
                    #"new ordinal occurrence:": [""]
                    }
            return commands_templates
    def get_cmd_and_shortcuts(self):
        new_cmd_std_shrt = {
            "new:": "n",
            "new school:": "nsc",
            "new micro:": "nmi",
            "new location:": "nl",
            "new event:": "nev",
            "new food:": "nf",
            "new simple food:": "nsf",
            "new importance:": "ni",
            "new recipe:": "nr",
            "new habit:": "nh",
            "new start time:": "nst",
            "new note:": "nn",
            "new ordinal occurrence:": "noc",
        }
        return new_cmd_std_shrt
    def get_init_dict_params(self, cmd_type, all_params, commands_templates):
        if cmd_type != "new":
            cmd_type_child = cmd_type.replace("new", "").strip()
        else:
            cmd_type_child = "new"
        len_other_params = len(commands_templates[cmd_type+":"])
        print(f"len_other_params: {len_other_params}")
        print(f"names: {all_params[1:-len_other_params]}")
        return {"cmd_type" : "new", "cmd_type_child" : cmd_type_child, "names": all_params[1:-len_other_params]}

class Edit_Options(Options):
    def get_commands_templates(self):
        commands_template = {
                "rename:": ["new_name"], 
                "edit date:": ["date", "yr"], 
                "edit importance:": ["new_importance"], 
                "edit repeating:" : ["rep"],
                "edit location:" : ["location"],
                "edit before_time:" : ["before_time"],
            }
        return commands_template
    def get_cmd_and_shortcuts(self):
        edit_cmd_std_shrt = {
            "rename:": "r ",
            "edit date:": "ed ",
            "edit repeating:": "er ",
            "edit importance:": "ei ",
            "edit location:": "el ",
            "edit before_time:": "ebt "
        }
        return edit_cmd_std_shrt
    def get_init_dict_params(self, cmd_type, all_params, commands_templates):
        cmd_type_child = cmd_type.replace("edit ", "")
        len_other_params = len(commands_templates[cmd_type+":"])
        return {"cmd_type" : "edit", "cmd_type_child": cmd_type_child, "names": all_params[1:-len_other_params]}

class Delete_Options(Options):
    def get_commands_templates(self):
        commands_templates = {
                "delete:": []
            }
        return commands_templates
    def get_cmd_and_shortcuts(self):
        delete_cmd_std_shrt = {
            "delete:": "d "
        }
        return delete_cmd_std_shrt

class Show_Options(Options):
    def get_commands_templates(self):
        commands_templates = {
                "show:": [], 
                "show location:": [], 
                "show recipes ingredients:": [], 
                "show missing ingredients:": []
            }
        return commands_templates
    def get_cmd_and_shortcuts(self):
        show_cmd_std_shrt = {
            #0param
            #"show: rules": "sr ",
            #1param
            "show:": "s ",
            "show location:": "sl ",
            #infparam
            "show missing ingredients:": "smi ",
            "show recipes ingredients:": "sri ",
        }
        return show_cmd_std_shrt

class Undo_Options(Options):
    def get_commands_templates(self):
        commands_templates = {
                "undo complete:": []
            }
        return commands_templates
    def get_cmd_and_shortcuts(self):
        undo_cmd_std_shrt = {
            "undo complete:": "uc ",
        }
        return undo_cmd_std_shrt
    def get_init_dict_params(self, cmd_type, all_params):
            if cmd_type != "undo":
                cmd_type_child = cmd_type.replace("undo", "").strip()
            else:
                cmd_type_child = "undo"
            return {"cmd_type" : "undo", "cmd_type_child" : cmd_type_child, "names": all_params[1:]}

class Help_Options(Options):
    def get_commands_templates(self):
        commands_templates = {
                "help:": []
            }
        return commands_templates
    def get_cmd_and_shortcuts(self):
        help_cmd_std_shrt = {
            "help:": "h ",
        }
        return help_cmd_std_shrt

class Update_Options(Options):
    def get_command_templates(self):
        commands_templates = {
                "update barcodes:": [], 
                "update school:": [], 
                "update manual sort:": []
            }
        return commands_templates
    def get_cmd_and_shortcuts(self):
        update_cmd_std_shrt = {
            "update barcodes": "ub",
            "update school": "usc",
            "update manual sort" : "ums"
        }
        return update_cmd_std_shrt

class Display_Options(Options):
    def get_commands_templates(self):
        commands_templates = {
                "begin again": [], 
                "clear": [], 
                "restart": [], 
                "hide:": [], 
                "before:":[]
            }
        return commands_templates
    def get_cmd_and_shortcuts(self):
        display_cmd_std_shrt = {
            "begin again": "ba",
            "clear": "cl",
            "restart": "res",
            "hide:": "hi",
            "before:": "be"
        }
        return display_cmd_std_shrt


#input
def get_input_with_timeout(timeout):
        while True:
            ready, _, _ = select.select([sys.stdin], [], [], timeout)
            if not ready:
                return None
            cmd = input("Input: ")
            if not cmd:
                continue
            if cmd.startswith(" "):
                cmd = cmd[1:]

            cmds = [
                (starts_with_either_cmd(cmd, "complete", "c") or cmd.startswith("done"), lambda: Complete_Options().run(cmd)),
                (starts_with_either_cmd(cmd, "new", "n"), lambda: New_Options().run(cmd)),
                (starts_with_either_cmd(cmd, "edit", "e") or starts_with_either_cmd(cmd, "rename", "r "), lambda: Edit_Options().run(cmd)),
                (starts_with_either_cmd(cmd, "delete", "d"), lambda: Delete_Options().run(cmd)),
                (starts_with_either_cmd(cmd, "show", "s"), lambda: Show_Options().run(cmd)),
                (starts_with_either_cmd(cmd, "update", "up"), lambda: Update_Options().run(cmd)),
                (starts_with_either_cmd(cmd, "undo", "un"), lambda: Undo_Options().run(cmd)),

                (
                    starts_with_either_cmd(cmd, "begin again", "ba")
                    or starts_with_either_cmd(cmd, "clear", "cl")
                    or starts_with_either_cmd(cmd, "restart", "res")
                    or starts_with_either_cmd(cmd, "hide", "hi")
                    or starts_with_either_cmd(cmd, "before", "be"),
                    lambda: Display_Options().run(cmd)
                ),

                (starts_with_either_cmd(cmd, "help", "h "), lambda: Help_Options().run(cmd))
            ]
            for condition, function in cmds:
                if condition:
                    return function()
            print("command not recognized: " + str(cmd))
            get_input_with_timeout(timeout)

















