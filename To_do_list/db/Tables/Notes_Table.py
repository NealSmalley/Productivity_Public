from To_do_list.utils.Helper_cmds import remove_cmd_from_input
from To_do_list.All_Cmds.New_task_cmds import inserting_new_task, shortcut_new_task
from To_do_list.utils.Datetime_helper import date_to_datetime
from To_do_list.db.Tables.Shared_Table_Functions import create_table, get_task, show_table, get_conn
from To_do_list.db.turso_http import execute, fetch_all


def create_notes_table():
    create_table(
        """
            CREATE TABLE IF NOT EXISTS note_tasks (
                task_note TEXT,
                task_name TEXT,
                UNIQUE(task_note)
            )
        """
    )

def input_note(cmd):
    if cmd.startswith("note:"):
        cmd = remove_cmd_from_input(cmd, "note:", "an ")
        if "," in cmd:
            name, note = [x.strip() for x in cmd.split(",")]
            insert_note(name, note)
        else:
            raise Exception("missing comma")
    else:
        raise Exception("invalid command")

def create_note_table():
        table = """
            CREATE TABLE IF NOT EXISTS notes (
                name TEXT,
                note TEXT,
                UNIQUE(name)
            )
        """
        create_table(table)

def insert_note(name, note):
    print("insert_note")
    result = execute(
        """
        INSERT OR IGNORE INTO notes (
            name, note
        )
        VALUES (?, ?)
        """,
        (name, note),
    )

    if result["affected_row_count"] == 0:
        return "duplicate"

    return "successfully inserted to note table"

def delete_note_task(name):
    script = "SELECT * FROM notes WHERE name = ?"

    if get_task(name, script):
        try:
            execute(
                """
                DELETE FROM notes
                WHERE name = ?
                """,
                (name.strip(),),
            )
            print("successfully deleted note", name)
        except Exception:
            print("Error: didn't delete note", name)
    # else:
    #     print("not in consistency note:", name)

def show_note_table():
    show_table("notes")

def get_all_notes():
    rows = fetch_all("SELECT name FROM notes")
    return [row["name"] for row in rows]

def drop_notes_table():
    execute("DROP TABLE IF EXISTS notes")

def get_note(name):
    script = "SELECT * FROM notes WHERE name = ?"
    task = get_task(name, script)
    if task is not None:
        return task
    else:
        return None

def update_note(name, note):
    script = """
        UPDATE notes
        SET note = ?
        WHERE name = ?
    """
    execute(script, [note, name])