import subprocess


def test_flake8_no_errors():
    """Run flake8 and fail if there are linting errors."""
    proc = subprocess.run(
        ["flake8", "--max-line-length", "88"],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        print(proc.stdout)
        print(proc.stderr)
    assert proc.returncode == 0, "flake8 reported linting issues"
