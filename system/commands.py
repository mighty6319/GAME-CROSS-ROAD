import re

from system.storage import (
    add_game,
    remove_game,
    load_games,
    update_game_path,
    rename_game
)

from assets.style import show_message


def parse_add_command(command):

    pattern = r'^\+\s+"([^"]+)"\s+"([^"]+)"\s*$'

    match = re.match(pattern, command)

    if not match:
        return None

    return match.group(1).strip(), match.group(2).strip()


def parse_two_arguments(command, action):

    pattern = (
        r'^' + re.escape(action) +
        r'\s+"([^"]+)"\s+"([^"]+)"\s*$'
    )

    match = re.match(pattern, command, re.IGNORECASE)

    if not match:
        return None

    return match.group(1).strip(), match.group(2).strip()


def process_command(command):

    command = command.strip()

    if command.lower() == "/help":
        show_help()
        return True

    if command.lower() == "/exit":
        return False

    # ADD GAME

    if command.startswith("+"):

        parsed = parse_add_command(command)

        if not parsed:
            show_message(
                'Usage: + "Game Name" "Full Game Path"',
                "error"
            )
            return True

        name, path = parsed

        success, message = add_game(name, path)

        show_message(
            message,
            "success" if success else "error"
        )

        return True

    # REMOVE GAME

    if command.startswith("-"):

        name = command[1:].strip()

        if name.startswith('"') and name.endswith('"'):
            name = name[1:-1]

        if not name:
            show_message('Usage: - "Game Name"', "warning")
            return True

        game = next(
            (
                g for g in load_games()
                if g["name"].casefold() == name.casefold()
            ),
            None
        )

        if not game:
            show_message("Game not found!", "error")
            return True

        print(
            f"\n  Are you sure you want to remove "
            f"{game['name']} from the menu?"
        )

        confirmation = input("  Confirm [Y/N]: ").strip().lower()

        if confirmation == "y":

            if remove_game(name):
                show_message(
                    "Game removed from menu!",
                    "success"
                )

        else:
            show_message("Removal cancelled.", "warning")

        return True

    # UPDATE GAME PATH

    if command.lower().startswith("/update"):

        parsed = parse_two_arguments(command, "/update")

        if not parsed:
            show_message(
                'Usage: /update "Game Name" "New Game Path"',
                "error"
            )
            return True

        name, new_path = parsed

        success, message = update_game_path(name, new_path)

        show_message(
            message,
            "success" if success else "error"
        )

        return True

    # EDIT GAME NAME

    if command.lower().startswith("/editname"):

        parsed = parse_two_arguments(command, "/editname")

        if not parsed:
            show_message(
                'Usage: /editname "Old Name" "New Name"',
                "error"
            )
            return True

        old_name, new_name = parsed

        success, message = rename_game(old_name, new_name)

        show_message(
            message,
            "success" if success else "error"
        )

        return True

    show_message("Unknown command. Type /help.", "error")

    return True


def show_help():

    print("""
  ╔════════════════════════════════════════════════╗
  ║              CROSS ROAD HELP                   ║
  ╠════════════════════════════════════════════════╣
  ║                                                ║
  ║  /help                     Show all commands   ║
  ║  /exit                     Close launcher      ║
  ║                                                ║
  ║  + "Name" "Path"           Add a game          ║
  ║  - "Name"                  Remove a game       ║
  ║                                                ║
  ║  /update "Name" "Path"     Update game path    ║
  ║  /editname "Old" "New"     Change game name    ║
  ║                                                ║
  ║  1, 2, 3...                Launch selected game║
  ║                                                ║
  ╚════════════════════════════════════════════════╝
""")