from To_do_list.utils.Helper_cmds import remove_cmd_from_input
from To_do_list.All_Cmds.New_task_cmds import inserting_new_task, shortcut_new_task
from To_do_list.utils.Datetime_helper import date_to_datetime
from To_do_list.db.Tables.Shared_Table_Functions import create_table, get_task, show_table, get_conn
from To_do_list.db.turso_http import execute, fetch_all


def input_new_habit(cmd):
    if cmd.startswith("new habit:"):
        cmd = remove_cmd_from_input(cmd, "new habit:", "nh ")
        if "," in cmd:
            cmd_task_rep, cmd_task_name, cmd_task_date, cmd_task_yr = [x.strip() for x in cmd.split(",")]
            inserting_new_task(cmd_task_rep, cmd_task_name, cmd_task_date, cmd_task_yr)
            insert_consistency_task(cmd_task_name, "0")
        else:
            raise Exception("missing comma")
    elif cmd.startswith("h"):
        cmd_without_n = cmd.replace("nh", "", 1).strip()
        if cmd_without_n.startswith("o "):
            shortcut_new_task(cmd_without_n, "o")
        elif cmd_without_n.startswith("d "):
            shortcut_new_task(cmd_without_n, "d")
        elif cmd_without_n.startswith("w "):
            shortcut_new_task(cmd_without_n, "w")
        elif cmd_without_n.startswith("m "):
            shortcut_new_task(cmd_without_n, "m")
        elif cmd_without_n.startswith("y "):
            shortcut_new_task(cmd_without_n, "y")
        else:
            raise Exception("missing repetition after shortcut consistency cmd")
    else:
        raise Exception("invalid command")

def create_consistency_table():
        table = """
            CREATE TABLE IF NOT EXISTS consistency_tasks (
                name TEXT,
                count TEXT,
                UNIQUE(name)
            )
        """
        create_table(table)

def insert_consistency_task(name, count):
    result = execute(
        """
        INSERT OR IGNORE INTO consistency_tasks (
            name, count
        )
        VALUES (?, ?)
        """,
        (name, count),
    )

    if result["affected_row_count"] == 0:
        return "duplicate"

    return "successfully inserted to food table"

def delete_consistency_task(name):
    script = "SELECT * FROM consistency_tasks WHERE name = ?"

    if get_task(name, script):
        try:
            execute(
                """
                DELETE FROM consistency_tasks
                WHERE name = ?
                """,
                (name.strip(),),
            )
            print("successfully deleted consistency task", name)
        except Exception:
            print("Error: didn't delete consistency task", name)
    # else:
    #     print("not in consistency tasks:", name)

def show_consistency_table():
    show_table("consistency_tasks")

def get_all_consistency_tasks():
    rows = fetch_all("SELECT name FROM consistency_tasks")
    return [row["name"] for row in rows]

def drop_consistency_table():
    execute("DROP TABLE IF EXISTS consistency_tasks")

def get_consistency_task(name):
    script = "SELECT * FROM consistency_tasks WHERE name = ?"
    task = get_task(name, script)
    if task is not None:
        return task
    else:
        return None

def update_consistency_count(name, count):
    script = """
        UPDATE consistency_tasks
        SET count = ?
        WHERE name = ?
    """
    execute(script, [count, name])