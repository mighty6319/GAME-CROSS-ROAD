import os
import sys
import subprocess
from pathlib import Path


def launch_game(game):

    path = Path(game["path"]).expanduser()

    if not path.exists():
        print("\n  ERROR: Game path does not exist!")
        return

    print(f"\n  Launching {game['name']}...")

    try:

        if sys.platform == "win32":

            os.startfile(str(path))

        elif sys.platform.startswith("linux"):

            if path.is_dir():
                subprocess.Popen(["xdg-open", str(path)])
            else:
                subprocess.Popen(
                    [str(path)],
                    cwd=str(path.parent),
                    start_new_session=True
                )

        elif sys.platform == "darwin":

            subprocess.Popen(
                ["open", str(path)],
                start_new_session=True
            )

        else:
            print("  Unsupported operating system.")
            return

        print(f"\n  {game['name']} launched successfully!")

    except (OSError, subprocess.SubprocessError) as error:

        print(f"\n  Launch failed: {error}")