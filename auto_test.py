"""Automatic test runner that detects the environment and runs
the proper test script.

Logs are written to `logs/test_run.log` and the process exits with the
underlying test script status."""

import os
import platform
import subprocess
from datetime import datetime

LOG_DIR = "logs"
LOG_PATH = os.path.join(LOG_DIR, "test_run.log")


def _ensure_logs_dir() -> None:
    os.makedirs(LOG_DIR, exist_ok=True)


def _run_command(cmd, shell=False):
    proc = subprocess.run(cmd, capture_output=True, text=True, shell=shell)
    return proc.returncode, proc.stdout, proc.stderr


def _is_docker() -> bool:
    if os.environ.get("IN_DOCKER"):
        return True
    return os.path.exists("/.dockerenv")


def main() -> int:
    _ensure_logs_dir()
    start_ts = datetime.utcnow().isoformat() + "Z"

    if _is_docker():
        cmd = ["bash", "run_test.sh"]
        env_note = "docker"
    else:
        system = platform.system().lower()
        if system == "windows":
            cmd = ["cmd", "/c", "run_test.bat"]
            env_note = "windows"
        else:
            cmd = ["bash", "run_test.sh"]
            env_note = "unix"

    rc, out, err = _run_command(cmd)

    with open(LOG_PATH, "a", encoding="utf-8") as fh:
        fh.write(f"[{start_ts}] Running tests for environment: {env_note}\n")
        if out:
            fh.write("--- STDOUT ---\n")
            fh.write(out)
        if err:
            fh.write("--- STDERR ---\n")
            fh.write(err)

        ts = datetime.utcnow().isoformat() + "Z"
        if rc == 0:
            fh.write(f"[{ts}] TEST PASSED\n\n")
        else:
            fh.write(f"[{ts}] TEST FAILED (exit code {rc})\n\n")

    return rc


if __name__ == "__main__":
    raise SystemExit(main())
