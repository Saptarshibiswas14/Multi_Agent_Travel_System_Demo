import os
import subprocess
import sys


ROOT = os.path.dirname(os.path.abspath(__file__))
VENV_PYTHON = os.path.join(ROOT, "langgraph_env3", "Scripts", "python.exe")
APP_MAIN = os.path.join(ROOT, "langgraph_env3", "main.py")

if not os.path.exists(VENV_PYTHON):
    raise FileNotFoundError(f"Virtual environment Python not found at: {VENV_PYTHON}")

if not os.path.exists(APP_MAIN):
    raise FileNotFoundError(f"Application file not found at: {APP_MAIN}")

subprocess.run([VENV_PYTHON, APP_MAIN], cwd=os.path.join(ROOT, "langgraph_env3"), check=True)
