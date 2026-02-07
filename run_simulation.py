#!/usr/bin/env python3
"""
Auto-run simulation for a few steps
Each run creates a new simulation with auto-generated name (timestamp-based)
"""
import subprocess
import sys
import os

os.chdir("reverie/backend_server")

# Commands: 
# 1. Press Enter to use auto-naming for simulation
# 2. run 5 - Run 5 steps
# 3. save - Save the simulation
# 4. fin - Finish
commands = """
run 5
save
fin
"""

print("Starting simulation...")
print("(Auto-naming will create a new simulation folder with timestamp)")
process = subprocess.Popen(
    ["uv", "run", "python", "reverie.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    encoding='utf-8',
    errors='ignore'
)

stdout, _ = process.communicate(input=commands, timeout=600)

# Write output to file with timestamp
import datetime
timestamp = datetime.datetime.now().strftime("%m%d_%H%M%S")
log_file = f"../../simulation_output_{timestamp}.log"
with open(log_file, "w", encoding="utf-8") as f:
    f.write(stdout)

# Extract simulation name from output
sim_name = None
for line in stdout.split('\n'):
    if "[START] Fork:" in line:
        parts = line.split("-> New: '")
        if len(parts) > 1:
            sim_name = parts[1].rstrip("'")
            break

print(f"\nSimulation completed!")
if sim_name:
    print(f"Simulation name: {sim_name}")
print(f"Log saved to: {log_file}")
print("\nLast 20 lines:")
lines = stdout.split('\n')
for line in lines[-20:]:
    if line.strip():
        try:
            print(line)
        except:
            pass
