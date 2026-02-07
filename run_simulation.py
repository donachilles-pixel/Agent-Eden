#!/usr/bin/env python3
"""
Auto-run simulation for a few steps
"""
import subprocess
import sys
import os

os.chdir("reverie/backend_server")

# Commands to run simulation
commands = """run 30
save
fin
"""

print("Starting simulation...")
process = subprocess.Popen(
    ["uv", "run", "python", "reverie.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    encoding='utf-8',
    errors='ignore'  # Ignore encoding errors
)

stdout, _ = process.communicate(input=commands, timeout=600)

# Write output to file instead of printing to avoid encoding issues
with open("../../simulation_output.log", "w", encoding="utf-8") as f:
    f.write(stdout)

print("Simulation completed! Output saved to simulation_output.log")
print("\nLast 30 lines of output:")
lines = stdout.split('\n')
for line in lines[-30:]:
    try:
        print(line)
    except:
        pass  # Skip lines that can't be printed
