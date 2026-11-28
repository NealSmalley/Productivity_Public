from To_do_list.utils.Helper_cmds import remove_cmd_from_input
from To_do_list.utils.Datetime_helper import date_to_datetime
from To_do_list.db.turso_http import execute, fetch_all
from To_do_list.db.turso_http import fetch_one
from To_do_list.db.Tables.Shared_Table_Functions import get_conn, create_table, get_date





def input_specific_time(cmd):
    if cmd.startswith("specific time:"):
        cmd = remove_cmd_from_input(cmd, "specific time:", "st ")
        if "," in cmd:
            cmd_task_name, cmd_task_date, cmd_task_yr = [x.strip() for x in cmd.split(",")]
            datetime = date_to_datetime(cmd_task_date, cmd_task_yr)
            task = [cmd_task_name, datetime]
            insert_new_start_time(task)
        else:
            raise Exception("missing comma")
    # elif cmd.startswith("h"):
    #     cmd_without_n = cmd.replace("nh", "", 1).strip()
    #     if cmd_without_n.startswith("o "):
    #         shortcut_new_task(cmd_without_n, "o")
    #     elif cmd_without_n.startswith("d "):
    #         shortcut_new_task(cmd_without_n, "d")
    #     elif cmd_without_n.startswith("w "):
    #         shortcut_new_task(cmd_without_n, "w")
    #     elif cmd_without_n.startswith("m "):
    #         shortcut_new_task(cmd_without_n, "m")
    #     elif cmd_without_n.startswith("y "):
    #         shortcut_new_task(cmd_without_n, "y")
    #     else:
    #         raise Exception("missing repetition after shortcut new cmd")
    else:
        raise Exception("invalid command")

def get_all_specific_time_tasks():
    rows = fetch_all("SELECT name, date FROM specific_time_table")
    #[row["name"] for row in rows]
    return rows

def create_specific_time_table():
    table = """
        CREATE TABLE IF NOT EXISTS specific_time_table (
            name TEXT,
            date TEXT,
            UNIQUE(name)
        )
    """
    create_table(table)

def get_start_date(name):
    script = """
        SELECT date
        FROM specific_time_table
        WHERE name = ?
    """

    row = fetch_one(script, (name,))

    if row:
        return row["date"]

    return None

def insert_new_start_time(task):
    name = task[0].strip()
    date = task[1]

    try:
        execute(
            """
            INSERT INTO specific_time_table (
                name, date
            )
            VALUES (?, ?)
            """,
            (name, date),
        )
        return "successfully inserted to specific_time_table"

    except RuntimeError as error:
        if "UNIQUE constraint failed" in str(error):
            print(f"Error: {name} already exists in specific_time_table")
            return "duplicate"
        else:
            raise

def delete_specific_time_task(name):
    execute(
        "DELETE FROM specific_time_table WHERE name = ?",
        (name,)
    )

def drop_specific_time_table():
    execute("DROP TABLE IF EXISTS specific_time_table")

def get_specific_time_task(name):
    result = fetch_one(
        """
        SELECT *
        FROM specific_time_table
        WHERE name = ?
        """,
        (name,)
    )

    if result is None:
        print("not found in specific_time_table:", name)
    else:
        print("success task found in specific_time_table:", result)

    return result