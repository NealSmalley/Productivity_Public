import sqlite3
from datetime import datetime
from turso_http import execute
from turso_http import fetch_all
from turso_http import fetch_one

def get_conn():
    conn = sqlite3.connect("tasks.db")
    return conn

def create_table(create_table_sql):
    execute(create_table_sql)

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

#micro insert has four parameters
#school insert has six parameters