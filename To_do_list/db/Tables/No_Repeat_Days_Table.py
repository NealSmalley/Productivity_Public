from To_do_list.db.turso_http import execute
from To_do_list.db.Tables.Shared_Table_Functions import get_conn


def no_repeating_days_table():
    execute("""
        CREATE TABLE IF NOT EXISTS no_repeating_days_table (
            name TEXT,
            day TEXT,
            UNIQUE(name)
        )
    """)