import os
import subprocess
import sys

def run():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    main_py = os.path.join(script_dir, "..", "main.py")
    subprocess.run([sys.executable, main_py])
