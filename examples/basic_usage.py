#!/usr/bin/env python3
"""
Basic usage example for env-guard.

This demonstrates the simplest way to use env-guard: validate on startup
and fail fast if the environment isn't configured correctly.

Run with:
    # First, set required environment variables
    export PORT=8000
    export DEBUG=false
    export HOST=localhost
    export DATABASE_URL=postgresql://localhost/mydb
    export DATABASE_POOL_SIZE=10
    export JWT_SECRET=my-secret
    export JWT_EXPIRY_HOURS=24
    export WEATHER_API_KEY=abc123
    export ENABLE_SIGNUP=true
    export ENABLE_DARK_MODE=false
    export MAX_UPLOAD_SIZE_MB=50

    # Then run the example
    python basic_usage.py
"""

import os
import sys

# Add parent directory to path for local development
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from env_guard import validate_env


def main():
    print("Starting application...")
    print()

    # This single line validates all environment variables
    # against the .env.example file in the current directory.
    #
    # If validation fails:
    #   - A colorized error report is printed
    #   - The process exits with code 1
    #
    # If validation passes:
    #   - A success message is printed
    #   - Your app continues running

    validate_env(example_path="examples/.env.example")

    # If we get here, all required env vars are present and correctly typed!
    print()
    print("Application started successfully!")
    print(f"  PORT: {os.environ.get('PORT')}")
    print(f"  DEBUG: {os.environ.get('DEBUG')}")
    print(f"  DATABASE_URL: {os.environ.get('DATABASE_URL')}")


if __name__ == "__main__":
    main()
