#!/usr/bin/env python3
"""
Example showing how to get typed values from env-guard.

Instead of reading os.environ and manually converting types,
use validate() to get properly typed Python values.

Run with:
    export PORT=8000
    export DEBUG=true
    export DATABASE_URL=postgresql://localhost/mydb
    export DATABASE_POOL_SIZE=10
    export JWT_SECRET=secret
    export JWT_EXPIRY_HOURS=24
    export WEATHER_API_KEY=abc123
    export ENABLE_SIGNUP=true
    export ENABLE_DARK_MODE=false
    export MAX_UPLOAD_SIZE_MB=50
    python typed_values.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from env_guard import validate, EnvValidationError


def main():
    print("Validating environment and extracting typed values...")
    print()

    try:
        # validate() returns a dict with properly typed values
        env = validate(example_path="examples/.env.example")

        # Now you have Python types, not strings!
        print("Typed environment values:")
        print(f"  PORT: {env['PORT']} (type: {type(env['PORT']).__name__})")
        print(f"  DEBUG: {env['DEBUG']} (type: {type(env['DEBUG']).__name__})")
        print(f"  DATABASE_POOL_SIZE: {env['DATABASE_POOL_SIZE']} (type: {type(env['DATABASE_POOL_SIZE']).__name__})")
        print(f"  JWT_EXPIRY_HOURS: {env['JWT_EXPIRY_HOURS']} (type: {type(env['JWT_EXPIRY_HOURS']).__name__})")
        print(f"  ENABLE_SIGNUP: {env['ENABLE_SIGNUP']} (type: {type(env['ENABLE_SIGNUP']).__name__})")
        print(f"  MAX_UPLOAD_SIZE_MB: {env['MAX_UPLOAD_SIZE_MB']} (type: {type(env['MAX_UPLOAD_SIZE_MB']).__name__})")
        print()

        # Use the typed values directly in your code
        if env["DEBUG"]:
            print("Debug mode is enabled!")

        pool_size = env["DATABASE_POOL_SIZE"]
        print(f"Creating database pool with {pool_size} connections...")

        max_upload = env["MAX_UPLOAD_SIZE_MB"]
        max_upload_bytes = max_upload * 1024 * 1024
        print(f"Max upload size: {max_upload_bytes:,} bytes")

    except EnvValidationError as e:
        print(f"Validation failed with {len(e.result.errors)} error(s)")
        for error in e.result.errors:
            print(f"  - {error.var_name}: {error.message}")
        sys.exit(1)


if __name__ == "__main__":
    main()
