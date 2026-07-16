import sqlite3
from datetime import datetime

def create_table(create_table_sql):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute(create_table_sql)

def show_table(table):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM "+table)
    rows = cur.fetchall()
    print(table+":")
    indented_rows(rows)
    conn.close()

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
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    try:
        cur.execute(script, (name.strip(),))
        result = cur.fetchone()
    except:
        print("Error: table doesn't have: ", name)
    finally:
        conn.close()
    return result

# get function for date
def get_date(script):
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute(script)
    row = cur.fetchone()
    conn.close()
    if row:
        return row[0]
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
    conn = sqlite3.connect("tasks.db")
    try:
        cur = conn.cursor()
        cur.execute(script, (task_name,))
        conn.commit()
    except:
        conn.rollback()
        raise
    finally:
        conn.close()


def insert_two(task, script):
    conn = sqlite3.connect("tasks.db")
    try:
        name = task[0]
        other = task[1]
        cur = conn.cursor()
        cur.execute(script, (name.strip(), other))
    except Exception as e:
        conn.rollback()
        raise Exception(f"Error: {e} and task: {task}")
    finally:
        conn.commit()

#micro insert has four parameters
#school insert has six parameters