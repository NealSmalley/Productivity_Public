import json
import os
import requests
import urllib.error
import urllib.request
from typing import Any


BASE_URL = os.environ["TURSO_HTTP_URL"].rstrip("/")
TURSO_HTTP_URL = BASE_URL + "/v2/pipeline"
TURSO_AUTH_TOKEN = os.environ["TURSO_AUTH_TOKEN"]

SESSION = requests.Session()

SESSION.headers.update({
    "Authorization": f"Bearer {TURSO_AUTH_TOKEN}",
    "Content-Type": "application/json",
})


def convert_argument(value: Any) -> dict:
    if value is None:
        return {"type": "null"}

    if isinstance(value, bool):
        return {
            "type": "integer",
            "value": "1" if value else "0",
        }

    if isinstance(value, int):
        return {
            "type": "integer",
            "value": str(value),
        }

    if isinstance(value, float):
        return {
            "type": "float",
            "value": str(value),
        }

    return {
        "type": "text",
        "value": str(value),
    }


def execute(sql: str, parameters: tuple = ()) -> dict:
    payload = {
        "requests": [
            {
                "type": "execute",
                "stmt": {
                    "sql": sql,
                    "args": [
                        convert_argument(value)
                        for value in parameters
                    ],
                },
            },
            {"type": "close"},
        ]
    }

    request = urllib.request.Request(
        TURSO_HTTP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {TURSO_AUTH_TOKEN}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))

    except urllib.error.HTTPError as error:
        response_body = error.read().decode("utf-8")
        raise RuntimeError(
            f"Turso returned HTTP {error.code}: {response_body}"
        ) from error

    except urllib.error.URLError as error:
        raise ConnectionError(
            f"Could not connect to Turso: {error.reason}"
        ) from error

    result = data["results"][0]

    if result["type"] != "ok":
        raise RuntimeError(f"Turso query failed: {result}")

    return result["response"]["result"]

def convert_cell(cell):
    if cell["type"] == "null":
        return None

    if cell["type"] == "integer":
        return int(cell["value"])

    if cell["type"] == "float":
        return float(cell["value"])

    if cell["type"] == "blob":
        return cell["base64"]

    return cell.get("value")


def fetch_all(sql, parameters=()):
    result = execute(sql, parameters)

    column_names = [
        column["name"]
        for column in result["cols"]
    ]

    rows = []

    for raw_row in result["rows"]:
        row = {}

        for column_name, cell in zip(column_names, raw_row):
            row[column_name] = convert_cell(cell)

        rows.append(row)

    return rows


def fetch_one(sql, parameters=()):
    rows = fetch_all(sql, parameters)

    if len(rows) == 0:
        return None

    return rows[0]


def execute_pipeline(requests_list):
    response = SESSION.post(
        TURSO_HTTP_URL,
        json={"requests": requests_list},
        timeout=30,
    )

    try:
        response.raise_for_status()
    except requests.HTTPError as error:
        raise RuntimeError(
            f"Turso HTTP request failed: "
            f"{response.status_code} {response.text}"
        ) from error

    data = response.json()

    # Turso may return HTTP 200 even when an individual SQL statement fails.
    for index, result in enumerate(data.get("results", [])):
        if result.get("type") == "error":
            raise RuntimeError(
                f"Turso pipeline statement {index} failed: {result}"
            )

    return data

def convert_argument(value):
    if value is None:
        return {"type": "null"}

    if isinstance(value, bool):
        return {
            "type": "integer",
            "value": str(int(value)),
        }

    if isinstance(value, int):
        return {
            "type": "integer",
            "value": str(value),
        }

    if isinstance(value, float):
        return {
            "type": "float",
            "value": value,
        }

    return {
        "type": "text",
        "value": str(value),
    }


def make_execute_request(sql, parameters=()):
    return {
        "type": "execute",
        "stmt": {
            "sql": sql,
            "args": [
                convert_argument(value)
                for value in parameters
            ],
        },
    }