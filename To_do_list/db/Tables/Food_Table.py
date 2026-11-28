
from ...utils.Datetime_helper import date_to_datetime
from ...db.Tables.Shared_Table_Functions import create_table, get_task, show_table, get_conn
from ...db.turso_http import execute, fetch_all


def create_food_table():
        table = """
            CREATE TABLE IF NOT EXISTS food_tasks (
                name TEXT,
                due TEXT,
                UNIQUE(name)
            )
        """
        create_table(table)

def insert_food(name, date, year):
    due = date_to_datetime(date, year)

    result = execute(
        """
        INSERT OR IGNORE INTO food_tasks (
            name, due
        )
        VALUES (?, ?)
        """,
        (name, due),
    )

    if result["affected_row_count"] == 0:
        return "duplicate"

    return "successfully inserted to food table"

def delete_food_task(name):
    script = "SELECT * FROM food_tasks WHERE name = ?"

    if get_task(name, script):
        try:
            execute(
                """
                DELETE FROM food_tasks
                WHERE name = ?
                """,
                (name.strip(),),
            )
            print("successfully deleted food task", name)
        except Exception:
            print("Error: didn't delete food task", name)
    # else:
    #     print("not in food tasks:", name)

def show_food_table():
    show_table("food_tasks")

def get_food(name):
    script = "SELECT * FROM food_tasks WHERE name = ?"
    return get_task(name, script)


def get_all_food():
    rows = fetch_all("SELECT name FROM food_tasks")
    print("show food table")
    show_food_table()
    print(f"rows: {rows}")
    return [row["name"] for row in rows]

def drop_food_table():
    execute("DROP TABLE IF EXISTS food_tasks")