"""Helpers to run the application from the scripts folder."""

from __future__ import annotations

import subprocess
import sys


def run() -> None:
    """Run the application using the Python executable and module invocation.

    Uses `python -m main` so module imports are resolved the same way when
    the package is installed or when running from the project root.
    """
    subprocess.run([sys.executable, "-m", "main"], check=True)


if __name__ == "__main__":
    run()
