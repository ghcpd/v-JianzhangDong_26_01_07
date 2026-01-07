import os
import subprocess
import sys


def run() -> None:
    """Run the main application script."""
    script = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "main.py"))
    subprocess.run([sys.executable, script], check=True)


if __name__ == "__main__":
    run()
