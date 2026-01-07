"""Small helper to run the application from the scripts directory."""

from pathlib import Path
import subprocess
import sys


def run() -> None:
    """Execute the project's main module."""
    script_dir = Path(__file__).resolve().parent
    main_path = script_dir.parent / "main.py"
    subprocess.run([sys.executable, str(main_path)], check=True)


if __name__ == "__main__":
    run()
