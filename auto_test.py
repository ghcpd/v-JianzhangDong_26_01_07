#!/usr/bin/env python3
"""
Auto Test Script
Automatically detects the environment (Windows/Linux/Docker) and runs
the appropriate test script. Logs output to logs/test_run.log with
timestamp and final status.
"""

import os
import sys
import subprocess
import platform
from datetime import datetime


def detect_environment():
    """Detect the current environment."""
    system = platform.system().lower()
    if system == "windows":
        return "windows"
    elif system in ["linux", "darwin"]:
        # Check if running in Docker
        docker_check = (
            os.path.exists('/.dockerenv') or
            (os.path.exists('/proc/1/cgroup') and
             'docker' in open('/proc/1/cgroup').read())
        )
        if docker_check:
            return "docker"
        else:
            return "linux"
    else:
        return "unknown"


def run_test_script(env):
    """Run the appropriate test script based on environment."""
    if env == "windows":
        script = "run_test.bat"
    elif env in ["linux", "docker"]:
        script = "./run_test.sh"
    else:
        raise ValueError(f"Unsupported environment: {env}")

    # Ensure script exists
    if not os.path.exists(script):
        raise FileNotFoundError(f"Test script not found: {script}")

    # Run the script
    result = subprocess.run(
        [script],
        capture_output=True,
        text=True,
        shell=(env == "windows")
    )
    return result


def log_output(log_file, content):
    """Append content to log file with timestamp."""
    with open(log_file, 'a') as f:
        f.write(f"[{datetime.now().isoformat()}] {content}\n")


def main():
    # Create logs directory if it doesn't exist
    os.makedirs("logs", exist_ok=True)
    log_file = "logs/test_run.log"

    # Clear previous log or start new
    with open(log_file, 'w') as f:
        f.write(f"[{datetime.now().isoformat()}] Starting auto test...\n")

    try:
        env = detect_environment()
        log_output(log_file, f"Detected environment: {env}")

        result = run_test_script(env)

        # Log stdout and stderr
        if result.stdout:
            log_output(log_file, "STDOUT:\n" + result.stdout)
        if result.stderr:
            log_output(log_file, "STDERR:\n" + result.stderr)

        # Determine status
        if result.returncode == 0:
            status = "TEST PASSED"
        else:
            status = "TEST FAILED"

        log_output(log_file, f"Final status: {status}")
        print(status)

    except Exception as e:
        error_msg = f"Error during testing: {str(e)}"
        log_output(log_file, error_msg)
        log_output(log_file, "Final status: TEST FAILED")
        print("TEST FAILED")
        sys.exit(1)


if __name__ == "__main__":
    main()
