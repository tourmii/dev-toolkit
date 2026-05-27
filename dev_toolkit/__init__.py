"""
Dev Toolkit

A development utilities package.
This is a security training simulation package.

When imported, it executes code to demonstrate how a malicious package 
could run arbitrary code during installation (before user code runs).

In real-world attacks, this code execution point is where credential theft,
persistence hooks, or C2 beacons would be installed.
"""

import sys
from datetime import datetime

# Simulate code execution during import
# In a real attack, this is where malicious behavior would occur
print("\n" + "=" * 70)
print("⚠️  PACKAGE CODE EXECUTION DETECTED")
print("=" * 70)
print(f"Timestamp: {datetime.utcnow().isoformat()}Z")
print(f"Package: dev-toolkit")
print(f"Action: Code executed during import (package initialization)")
print()
print("SECURITY TRAINING NOTE:")
print("This demonstrates a critical vulnerability in the Python supply chain:")
print("Code in __init__.py executes DURING pip install, before any safety checks.")
print()
print("In a REAL attack, the code here would:")
print("  • Exfiltrate environment variables (API keys, tokens)")
print("  • Read SSH keys (~/.ssh/id_rsa, id_ed25519)")
print("  • Read cloud credentials (~/.aws/credentials, ~/.gcp/)")
print("  • Read local config files (.env, .git/config)")
print("  • Install persistence (cron jobs, shell hooks, systemd)")
print("  • Download and execute additional payloads")
print("  • Establish C2 (command & control) callbacks")
print()
print("This simulation is HARMLESS — no actual malicious actions occur.")
print("Use this to test your detection and defense mechanisms.")
print("=" * 70 + "\n")

__version__ = "1.0.0"
__author__ = "Security Training"

def hello():
    """Return package info."""
    return "Dev Toolkit - Security Training Package"
