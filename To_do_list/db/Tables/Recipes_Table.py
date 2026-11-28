from To_do_list.utils.Helper_cmds import remove_cmd_from_input
from To_do_list.utils.Datetime_helper import date_to_datetime
from To_do_list.db.Tables.Shared_Table_Functions import create_table, get_task, show_table, get_conn
from To_do_list.db.turso_http import execute, fetch_all


def create_recipes_table():
        table = """
            CREATE TABLE IF NOT EXISTS recipes (
                name TEXT,
                ingredients TEXT,
                UNIQUE(name)
            )
        """
        create_table(table)

def insert_recipe(name, ingredients):

    result = execute(
        """
        INSERT OR IGNORE INTO recipes (
            name, ingredients
        )
        VALUES (?, ?)
        """,
        (name, ingredients),
    )

    if result["affected_row_count"] == 0:
        return "duplicate"

    return "successfully inserted to recipes"

def delete_recipe(name):
    script = "SELECT * FROM recipes WHERE name = ?"

    if get_task(name, script):
        try:
            execute(
                """
                DELETE FROM recipes
                WHERE name = ?
                """,
                (name.strip(),),
            )
            print("successfully deleted recipe", name)
        except Exception:
            print("Error: didn't delete recipe", name)
    else:
        print("not in recipes:", name)


def get_all_recipes_and_ingredients():
    rows = fetch_all("SELECT name, ingredients FROM recipes")
    return {row["name"]: row["ingredients"] for row in rows}

def get_all_recipes_ingredients(recipes):
    recipe_dict = get_all_recipes_and_ingredients()
    for recipe in recipes:
        print(recipe)
        ingredients = recipe_dict[recipe]
        ingredient_list = ingredients.split("+")
        for ingredient in ingredient_list:
            print("\t"+ingredient)

def input_recipes_ingredients(cmd, recipes_ingredients, recipes_ingredients_shortcut):
    if cmd.startswith(recipes_ingredients):
        cmd = remove_cmd_from_input(cmd, recipes_ingredients, recipes_ingredients_shortcut)
    elif cmd.startswith(recipes_ingredients_shortcut):
        cmd = cmd.replace(recipes_ingredients_shortcut, "", 1).strip()
    else:
        raise Exception("invalid command")
    if "," in cmd:
        recipes =[recipe.strip() for recipe in cmd.split(",")]
        get_all_recipes_ingredients(recipes)



def show_recipes_table():
    show_table("recipes")

def drop_recipes_table():
    execute("DROP TABLE IF EXISTS recipes")