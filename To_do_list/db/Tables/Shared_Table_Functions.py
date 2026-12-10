import sqlite3
from datetime import datetime
from ...db.turso_http import execute
from ...db.turso_http import fetch_all
from ...db.turso_http import fetch_one

def get_conn():
    conn = sqlite3.connect("tasks.db")
    return conn

def create_table(create_table_sql):
    execute(create_table_sql)

def create_table_1(table_name, columns):
    sql_cmd = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            name TEXT,
            due TEXT,
            UNIQUE(name)
        )
    """
    for (column_name, column_type) in columns:
        column_line = f"    {column_name} {column_type},\n"
        sql_cmd += column_line

    sql_cmd += f"UNIQUE({columns[0][0]})"
    sql_cmd += ")"

def show_table(table):
    rows = fetch_all(f"SELECT * FROM {table}")

    print(f"{table}:")
    indented_rows(rows)
    if rows == []:
        print(f"No tasks in {table}")

def indented_rows(rows):
    for row in rows:
        print("\t"+str(row))


# get functions
    # complete table (done)
    # daily table (done)
    # micro task table (done)
    # school task (done)
    # task (done)


def get_task(name, script):
    try:
        return fetch_one(script, (name,))
    except Exception:
        print("Error: table doesn't have:", name)
        return None

# get function for date
def get_date(script):
    row = fetch_one(script)
    if row:
        return row["date"]
    return None

def get_last_day_saved():
    cur_date = get_date("SELECT date FROM cur_date LIMIT 1")
    dt_obj = datetime.fromisoformat(cur_date)
    last_day = dt_obj.day
    return last_day

# Last_Week_Date_Tabe
# Cur_Date_Table

#
def insert_one(task_name, script):
    try:
        execute(script, (task_name,))
    except Exception as e:
        raise Exception(f"Error: {e} and task: {task_name}")


def insert_two(name, other, script):
    try:
        execute(script, (name.strip(), other))
    except Exception as e:
        raise Exception(f"Error: {e} and task: {name}")

def insert_multi(script, parameters):
    try:
        execute(script, parameters)
    except Exception as e:
        raise Exception(f"Error: {e} and parameters: {parameters}")

#micro insert has four parameters
#school insert has six parameters

if __name__ == "__main__":
    table_name = "test_table"
    columns = [(name, )]
    create_table_1(table_name, columns)

   