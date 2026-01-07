# Project: Code style fixes and test automation

This repository contains a small example Python project. I fixed code-style and linting issues, added tests and automation to reproduce the environment and run style/tests across platforms.

## What I changed / added ✅

- `report.json` — structured list of the style/lint issues found and what was fixed.
- Updated source files with PEP8/typing/docstring fixes: `main.py`, `service.py`, `utils.py`, `config.py`, `models/user.py`, `scripts/run_app.py`.
- `requirements.txt` — added development/test dependencies (`pytest`, `flake8`).
- `tests/test_project.py` — unit tests plus a `flake8`-based style check.
- `run_test.sh` and `run_test.bat` — platform-specific test runners (Linux/macOS and Windows).
- `auto_test.py` — detects environment (Windows / Unix / Docker), runs the appropriate test script and writes logs to `logs/test_run.log` with timestamps and final status.
- `setup.sh` — convenience script to create a virtual environment and install requirements.
- `Dockerfile` — minimal image that installs dependencies and runs `run_test.sh`.

## Setup (Linux / macOS)

1. Create a virtual environment and install dependencies:

   ./setup.sh

2. Activate the venv:

   source .venv/bin/activate

3. Run tests and style checks:

   ./run_test.sh

## Setup (Windows)

1. Install dependencies into your environment (for example, using a virtualenv).
2. Run tests and style checks:

   run_test.bat

## Automatic run

To let the project detect the environment and run the proper test script and log results:

python auto_test.py

Logs are appended to `logs/test_run.log`. Each run includes timestamps and a final status line: `TEST PASSED` or `TEST FAILED`.

## Running inside Docker

Build the image:

docker build -t project-test .

Run it:

docker run --rm project-test

The container will run the test script and its output will be visible in the container logs; the same `run_test.sh` is used inside the image.

## Inspecting results

- `report.json` — the detailed list of fixes that were applied.
- `logs/test_run.log` — chronological log of automatic test runs; look for the final `TEST PASSED` or `TEST FAILED` entry.

If you want, I can run the tests here (I will execute `python auto_test.py`).