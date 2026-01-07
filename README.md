# Project Linting & Test Automation ✅

This repository contains a small example Python project and the tooling to
ensure code style (flake8) and functional tests (pytest) pass on major
platforms (Linux/macOS/Windows) and in Docker.

## Files added or modified 🔧

- `report.json` — Structured list of linting issues found and fixes applied.
- `requirements.txt` — Minimal requirements to run tests and linter (`pytest`, `flake8`).
- `run_test.sh` — Linux/macOS script that runs `flake8` and `pytest`.
- `run_test.bat` — Windows batch script that runs `flake8` and `pytest`.
- `setup.sh` — Setup script to create a venv and install requirements (Linux/macOS).
- `Dockerfile` — Image that installs requirements and runs tests.
- `auto_test.py` — Detects environment and runs the appropriate test script, writing
  logs to `logs/test_run.log` with timestamps and a final `TEST PASSED`/`TEST FAILED` status.
- `tests/` — Pytest test suite including a `test_flake8.py` that fails if flake8 reports issues.

## Setup (Linux/macOS) 🔁

1. Create and activate a virtual environment:
   - `bash setup.sh`
2. To run tests/linter:
   - `./run_test.sh`

Make sure `run_test.sh` is executable: `chmod +x run_test.sh`.

## Setup (Windows) 🪟

1. Create a virtual environment:
   - `python -m venv .venv`
   - Activate: `.\.venv\Scripts\activate`
2. Install requirements:
   - `pip install -r requirements.txt`
3. Run tests:
   - `run_test.bat`

## Docker 🐳

Build and run tests in Docker:

```
docker build -t project-test .
docker run --rm project-test
```

## auto_test.py — Automatic runner 🧪

- Detects the environment (Windows/Linux/Docker) and executes the appropriate
  test script.
- Appends all output to `logs/test_run.log` with ISO timestamps and the final
  status line: `TEST PASSED` or `TEST FAILED (exit code N)`.

Examples:
- `python auto_test.py` (will pick `run_test.bat` on Windows, `run_test.sh` on Unix)
- In Docker set the env var `IS_DOCKER=1` to force Docker behavior.

## Logs

- All test outputs are appended to `logs/test_run.log` by `auto_test.py`.
- The file includes timestamps and a final status line indicating success or
  failure.

## Notes

- The repo now includes unit tests and a flake8-based test to enforce style.
- Run `pytest -q` to run the full test suite locally.
# Project linting & test automation

This repository contains small example code and automation to reproduce and verify code style (linting) fixes.

## Generated files and purpose ✅
- `report.json`: Structured report of the lint/style issues found and fixes applied.
- `requirements.txt`: Python test and linter dependencies (`pytest`, `flake8`).
- `run_test.sh`: Linux/macOS script to run `flake8` and `pytest`.
- `run_test.bat`: Windows script to run `flake8` and `pytest`.
- `setup.sh`: Create virtualenv and install dependencies (Linux/macOS).
- `Dockerfile`: Image to run tests in Docker.
- `auto_test.py`: Auto-detect environment (Windows/Linux/Docker) and run the appropriate test script, saving logs to `logs/test_run.log`.
- `logs/`: Directory for `test_run.log` outputs.

## Setup

Linux/macOS:

1. ./setup.sh
2. source .venv/bin/activate

Windows (PowerShell):

1. python -m venv .venv
2. .\.venv\Scripts\Activate.ps1
3. pip install -r requirements.txt

Docker:

1. docker build -t project-test .
2. docker run --rm project-test

## Running tests

- Linux/macOS: `./run_test.sh`
- Windows: `run_test.bat`
- To run automatically with environment detection: `python auto_test.py`

Logs are appended to `logs/test_run.log`. Each run includes timestamps and a final status line `TEST PASSED` or `TEST FAILED`.
