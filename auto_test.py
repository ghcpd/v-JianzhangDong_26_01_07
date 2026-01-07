"""Automatic test runner that detects environment and runs the proper
test script.

Writes logs to ``logs/test_run.log`` which include timestamps and a final
TEST PASSED/FAILED status based on exit codes from the test scripts.
"""

from __future__ import annotations

import datetime
import os
import platform
import subprocess
import sys
from pathlib import Path


LOG_DIR = Path("logs")
LOG_PATH = LOG_DIR / "test_run.log"


def _timestamp() -> str:
    # Use timezone-aware UTC timestamp to avoid deprecation warnings
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def run_script(script: str) -> int:
    proc = subprocess.run(script, shell=True, capture_output=True)
    out = proc.stdout.decode(errors="replace")
    err = proc.stderr.decode(errors="replace")
    LOG_DIR.mkdir(exist_ok=True)
    with LOG_PATH.open("a", encoding="utf-8") as fh:
        fh.write(f"[{_timestamp()}] Running: {script}\n")
        fh.write(out)
        if err:
            fh.write(err)
    return proc.returncode


def main() -> int:
    system = platform.system()
    # Heuristic for Docker: presence of /.dockerenv or environment variable
    in_docker = (
        os.path.exists("/.dockerenv")
        or os.getenv("IS_DOCKER", "") == "1"
    )
    if in_docker:
        script = "bash run_test.sh"
    elif system == "Windows":
        script = "run_test.bat"
    else:
        script = "./run_test.sh"

    rc = run_script(script)

    with LOG_PATH.open("a", encoding="utf-8") as fh:
        if rc == 0:
            fh.write(f"[{_timestamp()}] TEST PASSED\n")
        else:
            # Keep the line under 79 characters for linter compliance
            fh.write(
                f"[{_timestamp()}] TEST FAILED (exit code {rc})\n"
            )

    return 0 if rc == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
