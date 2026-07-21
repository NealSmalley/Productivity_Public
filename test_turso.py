from turso_http import execute


execute("""
    CREATE TABLE IF NOT EXISTS test_tasks (
        name TEXT PRIMARY KEY,
        due TEXT
    )
""")

execute(
    """
    INSERT OR REPLACE INTO test_tasks(name, due)
    VALUES (?, ?)
    """,
    ("Test task", "July 20"),
)

result = execute("""
    SELECT name, due
    FROM test_tasks
""")

print(result)