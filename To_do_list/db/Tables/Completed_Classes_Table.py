from ...db.turso_http import execute

def create_completed_classes_table():
    execute("""
        CREATE TABLE IF NOT EXISTS completed_classes (
            name TEXT,
            UNIQUE(name)
        )
    """)

def insert_completed_classes_table(classes):
    execute(
        """
        INSERT OR IGNORE INTO completed_classes (
            name
        )
        VALUES (?)
        """,
        (classes,),
    )

def get_all_completed_classes():
    result = execute(
        "SELECT name FROM completed_classes",
        []
    )

    return [
        row[0]["value"]
        for row in result["rows"]
    ]