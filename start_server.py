#!/usr/bin/env python3
"""
Start Django frontend server
"""
import subprocess
import os
import sys
import time

os.chdir("environment/frontend_server")

print("=" * 60)
print("Starting Generative Agents Frontend Server")
print("=" * 60)
print("URL: http://localhost:8000")
print("Simulator: http://localhost:8000/simulator_home")
print("=" * 60)
print("Press Ctrl+C to stop")
print()

try:
    subprocess.run(
        ["uv", "run", "python", "manage.py", "runserver", "0.0.0.0:8000"],
        check=True
    )
except KeyboardInterrupt:
    print("\n\nServer stopped.")
except Exception as e:
    print(f"\nError: {e}")
