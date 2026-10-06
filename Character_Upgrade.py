import sqlite3
from dataclasses import dataclass

DATABASE_NAME = "character.db"


@dataclass
class Character:
    name: str
    level: int
    xp: int
    coins: int
    strength: int
    intelligence: int
    discipline: int
    equipped_item: str


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_character_table():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS character (
                name TEXT PRIMARY KEY,
                level INTEGER NOT NULL DEFAULT 1,
                xp INTEGER NOT NULL DEFAULT 0,
                coins INTEGER NOT NULL DEFAULT 0,
                strength INTEGER NOT NULL DEFAULT 1,
                intelligence INTEGER NOT NULL DEFAULT 1,
                discipline INTEGER NOT NULL DEFAULT 1,
                equipped_item TEXT NOT NULL DEFAULT 'Basic Clothes'
            )
        """)


def create_character(name):
    with get_connection() as conn:
        conn.execute("""
            INSERT OR IGNORE INTO character (
                name,
                level,
                xp,
                coins,
                strength,
                intelligence,
                discipline,
                equipped_item
            )
            VALUES (?, 1, 0, 0, 1, 1, 1, 'Basic Clothes')
        """, (name,))


def get_character(name):
    with get_connection() as conn:
        row = conn.execute("""
            SELECT
                name,
                level,
                xp,
                coins,
                strength,
                intelligence,
                discipline,
                equipped_item
            FROM character
            WHERE name = ?
        """, (name,)).fetchone()

    if row is None:
        raise ValueError(f"Character '{name}' does not exist.")

    return Character(*row)


def xp_needed_for_next_level(level):
    return level * 100


def get_item_unlock(level):
    unlocks = {
        2: "Bronze Sword",
        3: "Leather Armor",
        5: "Silver Sword",
        7: "Knight Armor",
        10: "Golden Crown"
    }

    return unlocks.get(level)


def check_for_level_up(character):
    leveled_up = False

    while character.xp >= xp_needed_for_next_level(character.level):
        required_xp = xp_needed_for_next_level(character.level)

        character.xp -= required_xp
        character.level += 1
        character.strength += 1
        character.intelligence += 1
        character.discipline += 1

        leveled_up = True

        print(f"\nLevel up! {character.name} reached level {character.level}.")

        unlocked_item = get_item_unlock(character.level)

        if unlocked_item:
            character.equipped_item = unlocked_item
            print(f"New item unlocked: {unlocked_item}")

    return leveled_up


def complete_task(character_name, difficulty="medium", category="discipline"):
    rewards = {
        "easy": {
            "xp": 20,
            "coins": 5
        },
        "medium": {
            "xp": 50,
            "coins": 15
        },
        "hard": {
            "xp": 100,
            "coins": 30
        }
    }

    difficulty = difficulty.lower()
    category = category.lower()

    if difficulty not in rewards:
        raise ValueError("Difficulty must be easy, medium, or hard.")

    valid_categories = {
        "strength",
        "intelligence",
        "discipline"
    }

    if category not in valid_categories:
        raise ValueError(
            "Category must be strength, intelligence, or discipline."
        )

    character = get_character(character_name)

    xp_reward = rewards[difficulty]["xp"]
    coin_reward = rewards[difficulty]["coins"]

    character.xp += xp_reward
    character.coins += coin_reward

    current_stat = getattr(character, category)
    setattr(character, category, current_stat + 1)

    print(f"\nTask completed by {character.name}.")
    print(f"+{xp_reward} XP")
    print(f"+{coin_reward} coins")
    print(f"+1 {category}")

    check_for_level_up(character)
    save_character(character)

    return character


def save_character(character):
    with get_connection() as conn:
        conn.execute("""
            UPDATE character
            SET
                level = ?,
                xp = ?,
                coins = ?,
                strength = ?,
                intelligence = ?,
                discipline = ?,
                equipped_item = ?
            WHERE name = ?
        """, (
            character.level,
            character.xp,
            character.coins,
            character.strength,
            character.intelligence,
            character.discipline,
            character.equipped_item,
            character.name
        ))


def display_character(character):
    required_xp = xp_needed_for_next_level(character.level)

    print("\n" + "=" * 35)
    print(f"Character: {character.name}")
    print(f"Level: {character.level}")
    print(f"XP: {character.xp}/{required_xp}")
    print(f"Coins: {character.coins}")
    print(f"Strength: {character.strength}")
    print(f"Intelligence: {character.intelligence}")
    print(f"Discipline: {character.discipline}")
    print(f"Equipped item: {character.equipped_item}")
    print("=" * 35)


def main():
    create_character_table()

    character_name = input("Enter your character's name: ").strip()

    if not character_name:
        print("Character name cannot be empty.")
        return

    create_character(character_name)

    while True:
        character = get_character(character_name)
        display_character(character)

        print("\n1. Complete a task")
        print("2. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            difficulty = input(
                "Task difficulty (easy, medium, hard): "
            ).strip()

            category = input(
                "Task category "
                "(strength, intelligence, discipline): "
            ).strip()

            try:
                updated_character = complete_task(
                    character_name,
                    difficulty,
                    category
                )
                display_character(updated_character)

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            print("Character saved.")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()