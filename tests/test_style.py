import json
import subprocess
import sys


def _run(cmd):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)


def test_ruff_no_errors():
    res = _run([sys.executable, "-m", "ruff", "."])
    assert res.returncode == 0, res.stdout


def test_black_isort_check():
    res = _run([sys.executable, "-m", "black", "--check", "."])
    assert res.returncode == 0, res.stdout
    res = _run([sys.executable, "-m", "isort", "--check-only", "."])
    assert res.returncode == 0, res.stdout
