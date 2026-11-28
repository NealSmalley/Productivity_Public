
from To_do_list.db.Tables.Shared_Table_Functions import create_table, get_task, show_table
from To_do_list.db.turso_http import execute, fetch_all


def create_food_simplifier_table():
        table = """
            CREATE TABLE IF NOT EXISTS simple_foods (
                name TEXT,
                UNIQUE(name)
            )
        """
        create_table(table)

def insert_simple_food(name):
    name = name.lower()
    result = execute(
        """
        INSERT OR IGNORE INTO simple_foods (
            name
        )
        VALUES (?)
        """,
        (name,),
    )

    if result["affected_row_count"] == 0:
        return "duplicate"

    return "successfully inserted to simple_foods"

def delete_simple_food(name):
    script = "SELECT * FROM simple_foods WHERE name = ?"

    if get_task(name, script):
        try:
            execute(
                """
                DELETE FROM simple_foods
                WHERE name = ?
                """,
                (name.strip(),),
            )
            print("successfully deleted simple_foods", name)
        except Exception:
            print("Error: didn't delete simple_foods", name)
    else:
        print("not in simple_foods:", name)

def show_simple_foods_table():
    show_table("simple_foods")

def get_all_simple_foods():
    rows = fetch_all("SELECT name FROM simple_foods")
    return [row["name"] for row in rows]