@echo off
REM Run linters and tests
echo Running flake8...
flake8 --max-line-length 88

if %errorlevel% neq 0 (
  echo flake8 failed
  exit /b %errorlevel%
)

echo Running pytest...
pytest -q

if %errorlevel% neq 0 (
  echo pytest failed
  exit /b %errorlevel%
)

echo All tests and linters passed.
exit /b 0