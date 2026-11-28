
from ...db.turso_http import execute, fetch_one, fetch_all

def create_manual_sorted_table():
    execute("""
        CREATE TABLE IF NOT EXISTS manual_sorted_tasks (
            name TEXT,
            sort_order INTEGER,
            UNIQUE(name)
        )
    """)

def move_manual_sorted_task(name, new_sort_order):
    name_lower = name.lower()
    result = fetch_one("""
        SELECT sort_order
        FROM manual_sorted_tasks
        WHERE name = ?
    """, (name_lower,))

    if result is None:
        raise Exception(f"can't find manual sort order: {result} or name {name_lower}")

    old_sort_order = result["sort_order"]

    if old_sort_order == new_sort_order:
        return True

    if old_sort_order < new_sort_order:
        execute("""
            UPDATE manual_sorted_tasks
            SET sort_order = sort_order - 1
            WHERE sort_order > ?
              AND sort_order <= ?
        """, (old_sort_order, new_sort_order))

    else:
        execute("""
            UPDATE manual_sorted_tasks
            SET sort_order = sort_order + 1
            WHERE sort_order >= ?
              AND sort_order < ?
        """, (new_sort_order, old_sort_order))

    execute("""
        UPDATE manual_sorted_tasks
        SET sort_order = ?
        WHERE name = ?
    """, (new_sort_order, name_lower))

    return True

def insert_manual_sorted_task(name, sort_order):
    execute("""
        UPDATE manual_sorted_tasks
        SET sort_order = sort_order + 1
        WHERE sort_order >= ?
    """, (sort_order,))

    execute("""
        INSERT INTO manual_sorted_tasks (name, sort_order)
        VALUES (?, ?)
    """, (name, sort_order))

def manual_sorted_table_exists():
    result = fetch_one("""
        SELECT EXISTS (
            SELECT 1
            FROM sqlite_master
            WHERE type = 'table'
            AND name = 'manual_sorted_tasks'
        ) AS table_exists
    """)

    return bool(result["table_exists"])

def manual_sorted_tasks_has_tasks():
    result = fetch_one("""
        SELECT EXISTS (
            SELECT 1
            FROM manual_sorted_tasks
        ) AS has_tasks
    """)

    return bool(result["has_tasks"])


def get_manual_sorted_tasks():
    return fetch_all("""
        SELECT *
        FROM manual_sorted_tasks
        ORDER BY sort_order
    """)

def delete_manual_sorted_task(name):
    execute(
        "DELETE FROM manual_sorted_tasks WHERE name = ?",
        (name,),
    )

def drop_manual_sorted_table():
    execute("DROP TABLE IF EXISTS manual_sorted_tasks")