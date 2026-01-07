@echo off
echo Running linter (flake8)
python -m flake8 .
if %ERRORLEVEL% neq 0 (
  exit /b %ERRORLEVEL%
)
echo Running unit tests (pytest)
python -m pytest -q
if %ERRORLEVEL% neq 0 (
  exit /b %ERRORLEVEL%
)
echo All checks passed
