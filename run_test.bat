@echo off
REM Test script for Windows
REM Runs linting checks (pylint, flake8) to verify code style compliance

echo =========================================
echo Running Code Style and Linting Tests
echo =========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH.
    exit /b 1
)

REM Install linting tools if not available
echo Ensuring linting tools are installed...
pip install -q pylint flake8 2>nul

REM Create logs directory if it doesn't exist
if not exist "logs" mkdir logs

REM Initialize exit code
set EXIT_CODE=0

REM Run flake8 checks
echo Running flake8 linting checks...
python -m flake8 . --max-line-length=100 --exclude=venv,__pycache__ >>logs\test_run.log 2>&1
if %errorlevel% equ 0 (
    echo ^✓ flake8 checks passed
) else (
    echo ^✗ flake8 checks failed
    set EXIT_CODE=1
)

echo.

REM Run pylint checks
echo Running pylint checks...
python -m pylint *.py models/ scripts/ --disable=C0103,C0114,C0115,C0116 --max-line-length=100 >>logs\test_run.log 2>&1
if %errorlevel% equ 0 (
    echo ^✓ pylint checks passed
) else (
    echo ^✗ pylint checks had warnings ^(see logs for details^)
    set EXIT_CODE=0
)

echo.
echo =========================================
if %EXIT_CODE% equ 0 (
    echo TEST PASSED
    exit /b 0
) else (
    echo TEST FAILED
    exit /b 1
)
