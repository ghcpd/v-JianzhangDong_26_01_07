#!/usr/bin/env python3
"""Auto test runner: detects environment and runs the appropriate test script.
Logs output to logs/test_run.log and appends TEST PASSED or TEST FAILED with timestamp.
"""
import os
import platform
import subprocess
import datetime
import sys

LOG_PATH = os.path.join(os.path.dirname(__file__), "logs", "test_run.log")


def _now() -> str:
    return datetime.datetime.now().isoformat()


def run_command(command, shell=False):
    start = _now()
    running = " ".join(command) if isinstance(command, list) else command
    with open(LOG_PATH, "a", encoding="utf-8") as fh:
        fh.write(f"[{start}] Running: {running}\n")
        proc = subprocess.run(command, shell=shell)
        end = _now()
        fh.write(f"[{end}] Exit code: {proc.returncode}\n")
    return proc.returncode


def detect_and_run() -> int:
    # Check for Docker
    if os.path.exists("/.dockerenv"):
        script = "./run_test.sh"
        cmd = ["/bin/bash", script]
    elif platform.system() == "Windows":
        script = "run_test.bat"
        cmd = [script]
    else:
        script = "./run_test.sh"
        cmd = ["/bin/bash", script]

    rc = run_command(cmd)

    with open(LOG_PATH, "a", encoding="utf-8") as fh:
        status = "TEST PASSED" if rc == 0 else "TEST FAILED"
        fh.write(f"[{_now()}] {status}\n")

    return rc


if __name__ == "__main__":
    os.makedirs(os.path.join(os.path.dirname(__file__), "logs"), exist_ok=True)
    rc = detect_and_run()
    sys.exit(rc)
