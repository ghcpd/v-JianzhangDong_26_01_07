@echo off
REM Run linters and tests on Windows
python -m ruff . || exit /b %ERRORLEVEL%
python -m black --check . || exit /b %ERRORLEVEL%
python -m isort --check-only . || exit /b %ERRORLEVEL%
python -m pytest -q || exit /b %ERRORLEVEL%
