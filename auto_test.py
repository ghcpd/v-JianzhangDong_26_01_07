#!/usr/bin/env python3
"""
Auto Test Script - Automatic Environment Detection and Testing
=============================================================

This script automatically detects the current environment (Windows/Linux/Docker)
and runs the corresponding test script. It logs all output and determines
success or failure based on test script exit codes.

Usage:
    python auto_test.py

Output:
    - Logs are saved to logs/test_run.log
    - Final status (TEST PASSED or TEST FAILED) is appended to logs
    - Exit code reflects test success/failure
"""

import os
import sys
import subprocess
import platform
import datetime
from pathlib import Path


def get_environment():
    """
    Detect the current environment.
    
    Returns:
        str: One of 'windows', 'linux', 'macos', 'docker'
    """
    system = platform.system()
    
    if system == "Windows":
        return "windows"
    elif system == "Darwin":
        return "macos"
    elif system == "Linux":
        # Check if running in Docker
        if Path("/.dockerenv").exists() or Path("/run/.containerenv").exists():
            return "docker"
        return "linux"
    else:
        return "linux"  # Default to linux for unknown systems


def ensure_logs_directory():
    """Create logs directory if it doesn't exist."""
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    return logs_dir


def get_test_script(environment):
    """
    Get the appropriate test script for the environment.
    
    Args:
        environment (str): The detected environment
        
    Returns:
        tuple: (script_path, command_list)
    """
    if environment == "windows":
        return "run_test.bat", ["cmd.exe", "/c", "run_test.bat"]
    else:
        return "run_test.sh", ["bash", "run_test.sh"]


def run_tests(test_command, log_file):
    """
    Run the test script and capture output.
    
    Args:
        test_command (list): Command to execute
        log_file (Path): Path to log file
        
    Returns:
        tuple: (exit_code, output)
    """
    print(f"\n{'='*50}")
    print("AUTO TEST EXECUTION")
    print(f"{'='*50}")
    print(f"Timestamp: {datetime.datetime.now().isoformat()}")
    print(f"Environment: {get_environment().upper()}")
    print(f"Test Command: {' '.join(test_command)}")
    print(f"{'='*50}\n")
    
    try:
        with open(log_file, "a", encoding="utf-8") as lf:
            # Write header to log
            lf.write("\n" + "="*50 + "\n")
            lf.write(f"Test Run: {datetime.datetime.now().isoformat()}\n")
            lf.write(f"Environment: {get_environment().upper()}\n")
            lf.write(f"Command: {' '.join(test_command)}\n")
            lf.write("="*50 + "\n\n")
            
            # Run the test script
            result = subprocess.run(
                test_command,
                capture_output=False,
                text=True,
                timeout=300
            )
            
            exit_code = result.returncode
            
            return exit_code
    except subprocess.TimeoutExpired:
        print("ERROR: Test execution timed out (exceeded 5 minutes)")
        with open(log_file, "a", encoding="utf-8") as lf:
            lf.write("ERROR: Test execution timed out\n")
        return 1
    except Exception as e:
        print(f"ERROR: Failed to run tests: {e}")
        with open(log_file, "a", encoding="utf-8") as lf:
            lf.write(f"ERROR: Failed to run tests: {e}\n")
        return 1


def write_final_status(log_file, exit_code):
    """
    Write final test status to log file.
    
    Args:
        log_file (Path): Path to log file
        exit_code (int): Exit code from test script
    """
    with open(log_file, "a", encoding="utf-8") as lf:
        lf.write("\n" + "="*50 + "\n")
        lf.write(f"Final Status: {get_test_status(exit_code)}\n")
        lf.write(f"Exit Code: {exit_code}\n")
        lf.write(f"Completed: {datetime.datetime.now().isoformat()}\n")
        lf.write("="*50 + "\n\n")


def get_test_status(exit_code):
    """
    Get human-readable test status.
    
    Args:
        exit_code (int): Exit code from test script
        
    Returns:
        str: 'TEST PASSED' or 'TEST FAILED'
    """
    return "TEST PASSED" if exit_code == 0 else "TEST FAILED"


def main():
    """Main execution function."""
    # Ensure logs directory exists
    logs_dir = ensure_logs_directory()
    log_file = logs_dir / "test_run.log"
    
    # Create log file if it doesn't exist
    if not log_file.exists():
        log_file.write_text("")
    
    # Detect environment
    environment = get_environment()
    print(f"\n📍 Detected Environment: {environment.upper()}")
    
    # Get appropriate test script
    script_name, test_command = get_test_script(environment)
    print(f"📝 Running test script: {script_name}\n")
    
    # Check if test script exists
    if not Path(script_name).exists():
        error_msg = f"ERROR: Test script '{script_name}' not found"
        print(error_msg)
        with open(log_file, "a", encoding="utf-8") as lf:
            lf.write(error_msg + "\n")
        return 1
    
    # Run tests
    exit_code = run_tests(test_command, log_file)
    
    # Write final status
    write_final_status(log_file, exit_code)
    
    # Print final result
    status = get_test_status(exit_code)
    print(f"\n{'='*50}")
    print(f"Result: {status}")
    print(f"{'='*50}")
    print(f"\n📋 Log saved to: {log_file.absolute()}\n")
    
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
