#!/usr/bin/env python3
"""
Basic usage example with .env file loading.

This demonstrates how to use env-guard with a .env file.
python-dotenv loads the .env file into os.environ,
then env-guard validates it.

Run with:
    python basic_usage_with_dotenv.py
"""

import os
import sys

# Add parent directory to path for local development
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

# IMPORTANT: Load .env file BEFORE validation
from dotenv import load_dotenv

# Load .env file from project root (use override=True to override existing vars)
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"), override=True)

# Now validate - env-guard will check the loaded environment variables
from env_guard import validate_env


def main():
    print("Starting application...")
    print()

    # This validates all environment variables against .env.example
    # The .env file was already loaded by python-dotenv above
    validate_env(example_path="examples/.env.example")

    # If we get here, all required env vars are present and correctly typed!
    print()
    print("Application started successfully!")
    print(f"  PORT: {os.environ.get('PORT')}")
    print(f"  DEBUG: {os.environ.get('DEBUG')}")
    print(f"  DATABASE_URL: {os.environ.get('DATABASE_URL')}")


if __name__ == "__main__":
    main()
