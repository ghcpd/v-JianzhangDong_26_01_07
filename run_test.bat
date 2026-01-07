@echo off
if not exist logs mkdir logs

REM Run unit tests
python -m pytest -q
IF %ERRORLEVEL% NEQ 0 (
    exit /b %ERRORLEVEL%
)

REM Run style checks
flake8 .
exit /b %ERRORLEVEL%