# Python Project

This is a simple Python project that demonstrates user data retrieval and age calculation. The project includes linting fixes and comprehensive environment setup scripts.

## Project Structure

- `config.py`: Configuration constants (API URL, timeout)
- `main.py`: Main entry point that retrieves user info and calculates age
- `service.py`: Service layer for user data retrieval
- `utils.py`: Utility functions (age calculation)
- `models/user.py`: User model with mock data
- `scripts/run_app.py`: Script to run the main application
- `requirements.txt`: Python dependencies
- `Dockerfile`: Docker container configuration
- `setup.sh`: Environment setup script for Linux/macOS
- `run_test.sh`: Test script for Linux/macOS
- `run_test.bat`: Test script for Windows
- `auto_test.py`: Automated testing script with environment detection
- `report.json`: JSON report of identified and fixed linting issues

## Setup Instructions

### Prerequisites

- Python 3.14 or later
- For Docker setup: Docker installed

### Linux/macOS Setup

1. Make the setup script executable:
   ```bash
   chmod +x setup.sh
   ```

2. Run the setup script:
   ```bash
   ./setup.sh
   ```

   This will:
   - Create a virtual environment (`venv`)
   - Install dependencies from `requirements.txt`
   - Install flake8 for linting

3. Activate the virtual environment for future sessions:
   ```bash
   source venv/bin/activate
   ```

### Windows Setup

1. Create a virtual environment:
   ```cmd
   python -m venv .venv
   ```

2. Activate the virtual environment:
   ```cmd
   .venv\Scripts\activate
   ```

3. Install dependencies:
   ```cmd
   pip install -r requirements.txt
   pip install flake8
   ```

### Docker Setup

1. Build the Docker image:
   ```bash
   docker build -t python-project .
   ```

2. Run the container:
   ```bash
   docker run python-project
   ```

## Running the Application

### Direct Execution

```bash
python main.py
```

### Using the Run Script

```bash
python scripts/run_app.py
```

## Testing

### Manual Testing

#### Linux/macOS

```bash
./run_test.sh
```

#### Windows

```cmd
run_test.bat
```

### Automated Testing

Run the auto-test script which automatically detects the environment and runs the appropriate tests:

```bash
python auto_test.py
```

The script will:
- Detect the environment (Windows/Linux/Docker)
- Run the corresponding test script
- Log all output to `logs/test_run.log`
- Print final status (TEST PASSED or TEST FAILED)

## Log Interpretation

Test logs are stored in `logs/test_run.log` with timestamps. The log includes:

- Environment detection
- Test script output (stdout and stderr)
- Final status: "TEST PASSED" or "TEST FAILED"

Example log entry:
```
[2024-01-07T12:00:00.000000] Starting auto test...
[2024-01-07T12:00:00.001000] Detected environment: linux
[2024-01-07T12:00:00.002000] STDOUT:
Running linting tests...
Checking code style with flake8...
All tests passed!
[2024-01-07T12:00:00.003000] Final status: TEST PASSED
```

## Linting Report

The `report.json` file contains a detailed report of all linting issues that were identified and fixed:

- **Total issues**: 7
- **Severity breakdown**: 0 critical, 1 high, 2 medium, 4 low
- **Details**: Each issue includes file, line numbers, original code, updated code, and fix explanation

## Dependencies

- `pydantic==2.7.2`: Data validation
- `requests==2.32.1`: HTTP requests (not used in current code but included)
- `flake8`: Code linting (installed separately for testing)

## Code Quality

All code follows PEP 8 standards with a maximum line length of 88 characters. The project has been linted with flake8 and all issues have been resolved.