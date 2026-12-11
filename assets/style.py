
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RESET = "\033[0m"
CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
DIM = "\033[90m"
BOLD = "\033[1m"


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def show_header():
    clear_screen()

    print(CYAN + BOLD)
    print("  ╔════════════════════════════════════════════╗")
    print("  ║                                            ║")
    print("  ║        ----------\\\\GAMES//----------     ║")
    print("  ║                                            ║")
    print("  ╚════════════════════════════════════════════╝")
    print(RESET)


def show_menu(games):
    print(BLUE + "  YOUR GAME COLLECTION" + RESET)
    print(DIM + "  " + "─" * 44 + RESET)

    if not games:
        print(YELLOW + "\n  No games added yet." + RESET)
        print(DIM + "  Add a game using the + command." + RESET)

    else:
        for index, game in enumerate(games, start=1):
            print(
                f"  {CYAN}{index:02d}{RESET}."
                f"  {WHITE}{game['name']}{RESET}"
            )

    print(DIM + "\n  " + "─" * 44 + RESET)

    print(
        "\n  ┌──────────────────────────────────────┐"
    )
    print(
        "  │  Type /help to know available commands │"
    )
    print(
        "  └──────────────────────────────────────┘"
    )

    print("\n  Enter game number to launch.")


def show_message(message, kind="info"):
    colors = {
        "success": GREEN,
        "error": RED,
        "warning": YELLOW,
        "info": CYAN
    }

    color = colors.get(kind, WHITE)
    print(f"\n  {color}{message}{RESET}")
