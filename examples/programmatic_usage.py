#!/usr/bin/env python3
"""
Programmatic usage example for env-guard.

This shows how to use env-guard's lower-level APIs for more
control over the validation process.

Run with:
    python programmatic_usage.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from env_guard.validator import (
    parse_env_example,
    validate_environment,
    infer_type,
    InferredType,
)


def main():
    print("=" * 60)
    print("env-guard Programmatic API Demo")
    print("=" * 60)
    print()

    # 1. Type inference
    print("1. Type Inference Examples:")
    print("-" * 40)
    examples = ["8000", "true", "3.14", "localhost", "-42", "yes"]
    for value in examples:
        inferred = infer_type(value)
        print(f"   '{value}' -> {inferred}")
    print()

    # 2. Parse .env.example
    print("2. Parsing .env.example:")
    print("-" * 40)
    env_vars = parse_env_example("examples/.env.example")
    print(f"   Found {len(env_vars)} variables:")
    for var in env_vars[:5]:  # Show first 5
        optional_marker = " (optional)" if var.optional else ""
        print(f"   - {var.name}: {var.inferred_type}{optional_marker}")
    if len(env_vars) > 5:
        print(f"   ... and {len(env_vars) - 5} more")
    print()

    # 3. Validate against a custom environment
    print("3. Validation with Custom Environment:")
    print("-" * 40)

    # Create a test environment
    test_environ = {
        "PORT": "8080",
        "DEBUG": "true",
        "HOST": "localhost",
        "DATABASE_URL": "postgresql://test/db",
        "DATABASE_POOL_SIZE": "20",
        "JWT_SECRET": "test-secret",
        "JWT_EXPIRY_HOURS": "48",
        "WEATHER_API_KEY": "test-key",
        "ENABLE_SIGNUP": "false",
        "ENABLE_DARK_MODE": "true",
        "MAX_UPLOAD_SIZE_MB": "100",
        # Note: NOTIFICATION_WEBHOOK is optional and missing
    }

    result = validate_environment(env_vars, test_environ)

    if result.is_valid:
        print("   Validation PASSED!")
        print(f"   Validated {len(result.validated_values)} variables")
        print()
        print("   Sample typed values:")
        for key in ["PORT", "DEBUG", "DATABASE_POOL_SIZE"]:
            if key in result.validated_values:
                value = result.validated_values[key]
                print(f"     {key}: {value!r} ({type(value).__name__})")
    else:
        print("   Validation FAILED!")
        for error in result.errors:
            print(f"   - {error.message}")
    print()

    # 4. Demonstrate validation failure
    print("4. Validation Failure Demo:")
    print("-" * 40)

    bad_environ = {
        "PORT": "not-a-number",  # Type error
        "DEBUG": "maybe",        # Type error
        # Missing required variables...
    }

    result = validate_environment(env_vars, bad_environ)

    if not result.is_valid:
        print(f"   Found {len(result.errors)} error(s):")
        missing = [e for e in result.errors if e.error_type == "missing"]
        type_errors = [e for e in result.errors if e.error_type == "type_mismatch"]

        if missing:
            print(f"   Missing ({len(missing)}):")
            for error in missing[:3]:
                print(f"     - {error.var_name}")
            if len(missing) > 3:
                print(f"     ... and {len(missing) - 3} more")

        if type_errors:
            print(f"   Type mismatches ({len(type_errors)}):")
            for error in type_errors:
                print(f"     - {error.var_name}: {error.message}")

    print()
    print("=" * 60)
    print("Demo complete!")


if __name__ == "__main__":
    main()
