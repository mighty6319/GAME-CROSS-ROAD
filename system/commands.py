import re

from system.storage import add_game, remove_game, load_games
from assets.style import show_message


def parse_add_command(command):
    """
    Parses:
    + "Game Name" "Game Path"

    Preserves Windows backslashes and spaces.
    """

    pattern = r'^\+\s+"([^"]+)"\s+"([^"]+)"\s*$'
    match = re.match(pattern, command)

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

    show_message("Unknown command. Type /help.", "error")

    return True


def show_help():

    print("""
  ╔════════════════════════════════════════════╗
  ║              CROSS ROAD HELP               ║
  ╠════════════════════════════════════════════╣
  ║                                            ║
  ║  /help              Show all commands      ║
  ║  /exit              Close launcher         ║
  ║                                            ║
  ║  + "Name" "Path"    Add a game             ║
  ║  - "Name"           Remove a game          ║
  ║                                            ║
  ║  1, 2, 3...         Launch selected game   ║
  ║                                            ║
  ╚════════════════════════════════════════════╝
""")