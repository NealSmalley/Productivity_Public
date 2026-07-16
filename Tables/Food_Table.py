import sqlite3

from Datetime_helper import date_to_datetime
from Tables.Shared_Table_Functions import create_table, insert_two, get_task, show_table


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
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute(
            """
            INSERT OR IGNORE INTO food_tasks (
                name, due
            )
            VALUES (?, ?)
            """,
            (name, due)
        )
        conn.commit()
        if cur.rowcount == 0:
            return "duplicate"
        return "successfully inserted to food table"
    finally:
        conn.close()

def delete_food_task(name):
    script = "SELECT * FROM food_tasks WHERE name = ?"
    if get_task(name, script):
        conn = sqlite3.connect("tasks.db")
        try:
            cur = conn.cursor()
            cur.execute("""
                DELETE FROM food_tasks
                WHERE name = ?
            """, (name.strip(),)
            )
            conn.commit()
            print("successfully deleted food task", name)
        except:
            conn.rollback()
            print("Error: didn't delete food task", name)
        finally:
            conn.close()
    else:
        print("not in food tasks: ", name)

def show_food_table():
    show_table("food_tasks")