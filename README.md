# GAME CROSS ROAD

A cross-platform terminal-based game launcher.

## Requirements

- Python 3.10 or newer.
- Windows 10/11 or Linux.

## Windows Installation

1. Install Python.
2. Extract the GAME CROSS ROAD folder anywhere.
3. Open the folder.
4. Double-click START GAME CROSS ROAD.bat.

## Linux Installation

Open the project folder in Terminal.

Run:

chmod +x "START GAME CROSS ROAD.sh"

Then:

./"START GAME CROSS ROAD.sh"

## Commands

/help
Display available commands.

/exit
Close the launcher.

+ "Game Name" "Game Path"
Add a game.

- "Game Name"
Remove a game after confirmation.

1, 2, 3...
Launch a selected game.

## Example

+ "Forza Horizon 6" "C:\Games\Forza Horizon 6\forzahorizon6.exe"

## Game Storage

All game information is stored locally in:

data/games.json

Removing a game from the menu does not uninstall or delete its original files.

## Privacy

- No telemetry.
- No automatic uploads.
- No internet requirement for normal operation.
- No hidden game database.

## Portability

The launcher can be moved to another directory without changing its internal paths.

Keep START GAME CROSS ROAD.bat alongside GAME CROSS ROAD.py.