from turso_http import execute
from Tables.Shared_Table_Functions import get_conn


def no_repeating_days_table():
    execute("""
        CREATE TABLE IF NOT EXISTS no_repeating_days_table (
            name TEXT,
            day TEXT,
            UNIQUE(name)
        )
    """)