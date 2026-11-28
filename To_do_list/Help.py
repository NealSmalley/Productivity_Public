from To_do_list.All_Cmds.Show_cmds import input_show_table_cmd


def input_instructions():
    print("complete: task_name")
    print("new: task_type, task_name, Jan 12 by 11:59pm, 2026")
    print("help")

def input_help_cmd(cmd):
    if cmd == ("help"):
        print("other basic commands:")
        cmd_list = [
            "help: descriptions",
            "help: show",
            "help: complete",
            "help: delete",
            "help: new",
            "help: edit",
            "help: display",
            "help: information",
            "help: other",
            "help: all"
        ]
        for cmd in cmd_list:
            print("\t " + str(cmd))
    else:
        cmd = cmd.replace("help", "").strip()
        if cmd.startswith("show"):
            input_show_table_cmd()
        elif cmd.startswith("descriptions"):
            input_descriptions_cmd()
        elif cmd.startswith("complete"):
            input_complete_cmds()
        elif cmd.startswith("delete"):
            input_delete_cmds()
        elif cmd.startswith("new"):
            input_new_cmds()
        elif cmd.startswith("edit"):
            input_edit_cmds()
        elif cmd.startswith("display"):
            input_display_cmds()
        elif cmd.startswith("information"):
            input_information_cmds()
        elif cmd.startswith("other"):
            input_other_cmds()
        elif cmd.startswith("all"):
            input_all_cmds()
        else:
            raise Exception("unknown command: " + cmd)


def input_descriptions_cmd():
    cmd_descriptions = {
        "help show:" : "commands that display the tables",
        "help complete:" : "commands to complete tasks",
        "help delete:" : "commands to delete tasks",
        "help new:" : "commands to create new tasks",
        "help edit:" : "commands to edit tasks",
        "help display:" : "commands to manipulate the screen",
        "help information:" : "helpful information about the productivity",
        "help other:" : "miscellaneous commands",
        "help all:" : "shows all the commands",
        "show task_table:" : "show all the tasks that are not completed",
        "show micro_table:" : "show all the micro tasks",
        "show completed_table:" : "show all the completed tasks",
        "show daily_table:" : "show all the daily tasks",
        "show weekly_table:" : "show all the weekly tasks",
        "show monthly_table:" : "show all the monthly tasks",
        "show yearly_table:" : "show all the yearly tasks",
        "show once_table:" : "show all the once tasks",
        "show repeating_table:" : "show all the repeating tasks",
        "show school_table:" : "show all the school tasks",
        "show event_table:" : "show all the event tasks",
        "show cur_date_table:" : "show the current date",
        "show last_week_date_table:" : "show the last week date",
        "show backup_table:" : "show all the backup tasks",
        "show location_table:" : "show all the locations",
        "show importance_table:" : "show all the importance tasks",
        "show recipes:" : "show all the recipes",
        "show food:" : "show all the food tasks",
        "show specific_time:" : "show all the specific_time tasks",
        "show ordinal_occurrences:" : "show all the ordinal_occurrences tasks",
        "recipes ingredients:" : "show the ingredients your selected recipes",
        "done": "command completes the first tasks on the todo list",
        "undo complete:" : "command undos your last completed task",
        "multi complete:" : "command completes multiple tasks in a single line",
        "completed class:" : "command completes a class so you don't see the tasks from that class",
        "delete:" : "command deletes a task",
        "new micro:" : "command creates a new micro task",
        "school:" : "command school creates a new school task",
        "add location:" : "command adds a location to already existing task",
        "add event:" : "command labels an already existing task as an event",
        "importance:" : "command adds an importance number to an already existing task",
        "food:" : "command adds food to the food table",
        "simple food:" : "???",
        "add recipe:" : "command adds a recipe to recipes table",
        "new habit:" : "???",
        "specific time: " : "command adds a specific time you can start a task",
        "note: " : "command creates a note based on keyword",
        "wait:" : "command can make a task disappear for a specific amount of time",
        "edit_date:" : "command changes the date of an existing task",
        "rename:" : "command changes the name of an existing task",
        "edit date location:" : "???",
        "update barcodes" : "???",
        "update school" : "???",
        "edit_repeating" : "command changes the repetition of a task",
        "begin again" : "command will reload the todo list",
        "clear" : "command will clear the terminal",
        "restart" : "command will restart the python script",
        "location:" : "command shows all the tasks at a specific location",
        "shortcut" : "command will show all the shortcut commands",
        "rules" : "command will show all the rules to effectively use productivity",
        "missing ingredients:" : "command will show the missing ingredients for your selected recipes"
    }
    for key, value in cmd_descriptions.items():
        print("\t"+str(key))
        print("\t\t"+str(value))


def input_all_cmds():
    print("all commands:")
    input_show_table_cmd()
    input_complete_cmds()
    input_delete_cmds()
    input_new_cmds()
    input_edit_cmds()
    input_display_cmds()
    input_information_cmds()
    input_other_cmds()

def display_cmds(cmd_list):
    for cmd in cmd_list:
        print("\t " + str(cmd))

def input_other_cmds():
    cmd_list = [
        #inf params
        "missing ingredients: recipe_name1, recipe_name2, etc...",
    ]
    display_cmds(cmd_list)

def input_information_cmds():
    cmd_list = [
        "shortcut",
        "rules",
    ]
    display_cmds(cmd_list)

def input_display_cmds():
    cmd_list = [
        "begin again",
        "clear",
        "restart",
        "location: location",
    ]
    display_cmds(cmd_list)


def input_update_cmds():
    cmd_list = [
        "update barcodes",
        "update school"
    ]
    display_cmds(cmd_list)


def input_edit_cmds():
    cmd_list = [
        #2 param
        "wait: task_name, minutes",
        "rename: task_name, new_task_name",
        "edit date location: location, edit date",
        "edit repeating: task_name, new_repeating",
        #3 param
        "edit date: task_name, Jan 12 by 11:59pm, 2026",
    ]
    display_cmds(cmd_list)

def input_new_cmds():
    cmd_list = [
        #1 param
        "new event: event_name",
        "new food: food_name",
        "new simple food: food_name",
        "new habit: task_name",
        #2 param
        "new note: note_name, note description",
        "new location: task_name, location",
        "new importance: task_name, importance",
        #3 param
        "new start time: task_name, start_date, start_year",
        #5 param
        "new micro: task_rep, micro_task_name, main_task_name, micro_task_date, micro_task_yr",
        #6 param
        "new school: task_name, due_date, assignment_type, score, weight, class_type",
        #inf param but not first one
        "new recipe: recipe_name, ingredient1+ingredient2+etc...",

    ]
    display_cmds(cmd_list)

def input_delete_cmds():
    cmd_list = [
        "delete: task_name",
    ]
    display_cmds(cmd_list)


def input_complete_cmds():
    cmd_list = [
        "done",
        "undo complete: task_name",
        "multi complete: task_name1, task_name2, task_name3",
        "completed class: class_name"
    ]
    display_cmds(cmd_list)