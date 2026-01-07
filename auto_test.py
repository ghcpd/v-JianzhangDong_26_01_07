"""Detect environment and run the appropriate test script; log results.

Writes logs to logs/test_run.log with a timestamp and a final status line
(TEST PASSED / TEST FAILED). Exit code mirrors the test script exit code.
"""
from __future__ import annotations

import os
import platform
import subprocess
import sys
from datetime import datetime
from pathlib import Path


LOG_PATH = Path("logs") / "test_run.log"
ROOT = Path(__file__).parent


def in_docker() -> bool:
    if Path("/.dockerenv").exists():
        return True
    try:
        with open("/proc/1/cgroup", "rt") as fh:
            return "docker" in fh.read()
    except Exception:
        return False


def choose_command() -> list[str]:
    system = platform.system().lower()
    if in_docker():
        return [sys.executable, "-m", "pytest", "-q"]
    if system.startswith("win"):
        return ["cmd", "/c", "run_test.bat"]
    return ["bash", "run_test.sh"]


def main() -> int:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    cmd = choose_command()
    started = datetime.utcnow().isoformat() + "Z"

    with LOG_PATH.open("a", encoding="utf-8") as log:
        log.write(f"--- TEST RUN START: {started} ---\n")
        log.write(f"Running: {cmd!r}\n\n")
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        log.write(proc.stdout or "")
        log.write("\n")

        if proc.returncode == 0:
            log.write(f"TEST PASSED: exit_code=0\n")
        else:
            log.write(f"TEST FAILED: exit_code={proc.returncode}\n")

        log.write(f"--- TEST RUN END: {datetime.utcnow().isoformat()} ---\n\n")

    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
