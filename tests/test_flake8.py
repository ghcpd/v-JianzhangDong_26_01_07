import subprocess
import sys


def test_flake8_is_clean():
    """Run flake8 and fail if any linting issues are present."""
    proc = subprocess.run(
        [sys.executable, "-m", "flake8", "."], capture_output=True
    )
    if proc.returncode != 0:
        output = proc.stdout.decode() + proc.stderr.decode()
        raise AssertionError("flake8 found issues:\n" + output)
