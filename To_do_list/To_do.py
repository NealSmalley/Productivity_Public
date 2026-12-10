from To_do_list.All_Cmds.Cmds import Execute_Cmds
from To_do_list.All_Cmds.Complete_cmds import complete_individual_task
from To_do_list.Display import display
from To_do_list.Inputs import get_input_with_timeout
from To_do_list.db.Tables.Table import create_tables

#python -m To_do_list.To_do
def main():
    timeout = 600#10min
    create_tables()
    #replacing it with if completed just change the due date
    #complete_individual_task("HTTP Proxy Lab 2 - I\\/O Multiplexing")
    while True:
        display()
        command = get_input_with_timeout(timeout)
        if command is None:
            continue
        print("command:", command)
        Execute_Cmds().run(command, "cmd_type")
        # execute_cmds(command,timeout)




if __name__ == "__main__":
    main()
