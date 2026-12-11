import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATABASE = ROOT / "data" / "games.json"


def load_games():
    DATABASE.parent.mkdir(parents=True, exist_ok=True)

    if not DATABASE.exists():
        save_games([])

    try:
        with open(DATABASE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            return []

        games = data.get("games", [])

        if not isinstance(games, list):
            return []

        return [
            game for game in games
            if isinstance(game, dict)
            and isinstance(game.get("name"), str)
            and isinstance(game.get("path"), str)
        ]

    except (json.JSONDecodeError, OSError):
        return []


def save_games(games):
    DATABASE.parent.mkdir(parents=True, exist_ok=True)

    with open(DATABASE, "w", encoding="utf-8") as file:
        json.dump(
            {"games": games},
            file,
            indent=4,
            ensure_ascii=False
        )


def add_game(name, path):
    games = load_games()

    if any(g["name"].casefold() == name.casefold() for g in games):
        return False, "Game already exists!"

    games.append({
        "name": name,
        "path": path
    })

    save_games(games)

    return True, "Game added successfully!"


def remove_game(name):
    games = load_games()

    updated = [
        game for game in games
        if game["name"].casefold() != name.casefold()
    ]

    if len(updated) == len(games):
        return False

    save_games(updated)

    return True


# NEW: UPDATE GAME PATH
def update_game_path(name, new_path):

    games = load_games()

    for game in games:

        if game["name"].casefold() == name.casefold():

            game["path"] = new_path

            save_games(games)

            return True, "Game path updated successfully!"

    return False, "Game not found!"


# NEW: EDIT GAME NAME
def rename_game(old_name, new_name):

    games = load_games()

    target = next(
        (
            game for game in games
            if game["name"].casefold() == old_name.casefold()
        ),
        None
    )

    if not target:
        return False, "Game not found!"

    if not new_name.strip():
        return False, "New game name cannot be empty!"

    if any(
        game is not target
        and game["name"].casefold() == new_name.casefold()
        for game in games
    ):
        return False, "Another game already uses that name!"

    target["name"] = new_name

    save_games(games)

    return True, "Game name updated successfully!"