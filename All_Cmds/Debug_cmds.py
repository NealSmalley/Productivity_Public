import os
import sys

from All_Cmds.Delete_cmds import input_delete_from_table_cmd
from All_Cmds.Show_cmds import input_show_table_cmd


def debug_cmds():
    print("\n")
    print("debug commands:")
    input_show_table_cmd()
    input_delete_from_table_cmd()
    input_backup_table_cmd()
    print("reset current time:")
    print("\t reset_yesterday")

def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear 2>/dev/null')

def restart():
    clear_screen()
    print("restarting...")
    os.execv(sys.executable, [sys.executable] + sys.argv)


def input_backup_table_cmd():
    print("backup table")
    print("\t backup")