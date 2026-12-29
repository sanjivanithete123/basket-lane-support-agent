"""Run the test set in each mode: python compare.py"""
import os
import subprocess
import sys

for mode in ("rules", "model", "mix"):
    result = subprocess.run([sys.executable, "-m", "pytest", "tests/test_my_conversations.py", "-q"],
                            env={**os.environ, "AGENT_MODE": mode}, capture_output=True, text=True)
    print(mode, "->", result.stdout.strip().splitlines()[-1])
