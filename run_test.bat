@echo off

REM Test script for Windows
REM This script runs linting checks on the project

echo Running linting tests...

REM Check if virtual environment exists
if not exist ".venv" (
    echo Virtual environment not found. Please run setup.bat first.
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Run flake8 linting
echo Checking code style with flake8...
flake8 --max-line-length=88 --exclude=.venv .

REM Check exit code
if %errorlevel% equ 0 (
    echo All tests passed!
) else (
    echo Tests failed. Please fix the issues above.
    exit /b 1
)