"""Utility to run the application from the repository root."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def run() -> None:
    """Launch the project's main entrypoint using the current Python executable.

    Raises:
        subprocess.CalledProcessError: if the subprocess exits with a non-zero code.
    """
    repo_root = Path(__file__).resolve().parents[1]
    main_path = repo_root / "main.py"
    subprocess.run([sys.executable, str(main_path)], check=True)


if __name__ == "__main__":
    run()
