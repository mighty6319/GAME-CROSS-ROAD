# 🎮 GAME CROSS ROAD

**A lightweight, cross-platform terminal-based game launcher.**

GAME CROSS ROAD lets you manage and launch your favourite games from one simple terminal interface. Add, remove, rename, update game locations, and launch games using easy commands.

## ✨ Features

- 🎮 Launch games using numbered selection.
- ➕ Add games using their names and local paths.
- ➖ Remove games with confirmation.
- 📍 Update game paths without deleting entries.
- ✏️ Rename games without losing their saved paths.
- 💾 Persistent local game storage using JSON.
- 🔄 Automatic game list updates.
- 🖥️ Windows and Linux support.
- 📂 Portable folder structure.
- 🔒 No telemetry or automatic data uploads.
- ⚡ Lightweight and uses Python's standard library.

## 📋 Requirements

- Python 3.10 or newer.
- Windows 10/11 or Linux.
- No third-party Python packages required.

## 🚀 Installation

### Windows

1. Download or clone this repository.
2. Extract the project folder.
3. Install Python 3 if it isn't already installed.
4. Open the `GAME CROSS ROAD` folder.
5. Double-click:

`START GAME CROSS ROAD.bat`

### Linux

1. Download or clone this repository.
2. Extract the project folder.
3. Open the terminal inside the project folder.
4. Run:

```bash
chmod +x "START GAME CROSS ROAD.sh"
```

5. Start the launcher:

```bash
./"START GAME CROSS ROAD.sh"
```

## 🎯 Available Commands

| Command | Description |
|---|---|
| `/help` | Display all available commands |
| `/exit` | Close GAME CROSS ROAD |
| `+ "Name" "Path"` | Add a new game |
| `- "Name"` | Remove a game after confirmation |
| `/update "Name" "Path"` | Update an existing game's location |
| `/editname "Old" "New"` | Change an existing game's name |
| `1, 2, 3...` | Launch a game using its list number |

## ➕ Adding a Game

Syntax:

```text
+ "Game Name" "Game Path"
```

Example:

```text
+ "GTA V" "C:\Games\GTA V\GTA5.exe"
```

The game will automatically appear in your collection.

## ➖ Removing a Game

Syntax:

```text
- "Game Name"
```

Example:

```text
- "GTA V"
```

The launcher asks for confirmation before removing the game.

**Note:** Removing a game only removes its entry from GAME CROSS ROAD. Original game files remain untouched.

## 📍 Updating a Game Path

If a game has moved to another location, you don't need to remove and add it again.

Syntax:

```text
/update "Game Name" "New Game Path"
```

Example:

```text
/update "GTA V" "D:\New Games\GTA5.exe"
```

The existing game name and list position remain unchanged.

## ✏️ Editing a Game Name

Change a game's display name without affecting its saved location.

Syntax:

```text
/editname "Old Name" "New Name"
```

Example:

```text
/editname "gtav" "GTA V"
```

The existing game path remains unchanged.

## 🎮 Launching Games

All registered games appear in a numbered list.

Simply enter the corresponding number and press ENTER.

Example:

```text
1. GTA V
2. Minecraft
3. Forza Horizon 6
```

Entering `3` launches Forza Horizon 6.

The launcher remains available at the main menu after sending the launch request.

## 📁 Project Structure

```text
GAME CROSS ROAD/
│
├── GAME CROSS ROAD.py
├── START GAME CROSS ROAD.bat
├── START GAME CROSS ROAD.sh
│
├── data/
│   └── games.json
│
├── assets/
│   ├── logo.txt
│   └── style.py
│
├── system/
│   ├── commands.py
│   ├── launcher.py
│   └── storage.py
│
├── README.md
└── requirements.txt
```

## 💾 Data Storage

All registered games are stored locally in:

```text
data/games.json
```

The database stores:

- Game name
- Game location

The database is readable and editable using any text editor.

Game information persists after closing or restarting the launcher.

## 🖥️ Platform Compatibility

### Windows
Supports launching configured executable paths through Windows.

### Linux
Supports launching configured executable files and opening game directories.

Windows games may require Steam Proton or Wine to work on Linux.

Linux executable permissions may be required.

## 🔒 Privacy

GAME CROSS ROAD is designed to operate locally.

- No telemetry.
- No automatic uploads.
- No hidden game database.
- No internet connection required for normal operation.
- No modification or deletion of original game files.

## 📦 Portability

The project can be moved to another directory without manually changing its internal project paths.

Keep the Windows BAT launcher alongside `GAME CROSS ROAD.py`.

## 🛠️ Troubleshooting

**Python not found**

Install Python 3 and ensure it is available through PATH.

**Game path not found**

Use `/update` to correct the saved game location.

**Game already exists**

Use `/editname` to rename an existing entry or choose another name.

**Game fails to launch**

Verify the executable path and required permissions.

## 📜 License

Choose and add an appropriate open-source license before distributing the project.

---

**GAME CROSS ROAD**

*Your Games. One Destination.*