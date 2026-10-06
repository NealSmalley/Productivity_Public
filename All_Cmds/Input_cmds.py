
from turso_http import fetch_all







def missing_location_and_importance():
        print("missing_location_and_importance")
        missing_locations, missing_importance = get_missing_task_information()
        if missing_locations or missing_importance:
            if missing_locations:
                print("Add locations to the following tasks:")
                for missing_location in missing_locations:
                    print(f"\t {missing_location}")
            if missing_importance:
                print("Add importance to the following tasks:")
                for missing in missing_importance:
                    print(f"\t {missing}")
            empty_display_list = []
            input_commands(empty_display_list)

def get_missing_task_information():
    rows = fetch_all("""
        SELECT
            t.name,
            CASE
                WHEN tl.name IS NULL AND e.name IS NULL
                THEN 1
                ELSE 0
            END AS missing_location,
            CASE
                WHEN it.name IS NULL
                 AND e.name IS NULL
                 AND m.micro_task_name IS NULL
                THEN 1
                ELSE 0
            END AS missing_importance
        FROM tasks t
        LEFT JOIN task_locations tl
            ON t.name = tl.name
        LEFT JOIN importance_tasks it
            ON t.name = it.name
        LEFT JOIN events e
            ON t.name = e.name
        LEFT JOIN micro_tasks m
            ON t.name = m.micro_task_name
        WHERE
            (tl.name IS NULL AND e.name IS NULL)
            OR
            (
                it.name IS NULL
                AND e.name IS NULL
                AND m.micro_task_name IS NULL
            )
    """)

    missing_locations = []
    missing_importance = []

    for row in rows:
        if row["missing_location"] == 1:
            missing_locations.append(row["name"])

        if row["missing_importance"] == 1:
            missing_importance.append(row["name"])

    return missing_locations, missing_importance
