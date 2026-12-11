
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from assets.style import show_header, show_menu, show_message
from system.storage import load_games
from system.commands import process_command
from system.launcher import launch_game


def main():
    while True:
        games = load_games()

        show_header()
        show_menu(games)

        try:
            command = input("\n  CROSS ROAD > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\n  Closing GAME CROSS ROAD...")
            break

        if not command:
            continue

        if command.startswith("/"):
            if command.lower() == "/exit":
                print("\n  Goodbye!")
                break

        if command.isdigit():
            number = int(command)

            if 1 <= number <= len(games):
                launch_game(games[number - 1])
            else:
                show_message("Invalid game number!", "error")
            input("\n  Press ENTER to continue...")
            continue

        result = process_command(command)

        if result:
            input("\n  Press ENTER to continue...")


if __name__ == "__main__":
    main()
