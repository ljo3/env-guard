#!/usr/bin/env python3
"""
FastAPI integration example for env-guard.

This shows how to use env-guard with FastAPI to validate
environment variables before the app starts.

Install dependencies:
    pip install fastapi uvicorn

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
    uvicorn fastapi_app:app --reload
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

# Validate BEFORE importing FastAPI - fail fast!
from env_guard import validate

env = validate(example_path="examples/.env.example")

# Now we know the environment is valid
from fastapi import FastAPI

app = FastAPI(
    title="env-guard Example API",
    debug=env["DEBUG"],
)


@app.get("/")
def root():
    """Root endpoint showing current configuration."""
    return {
        "message": "env-guard FastAPI example",
        "config": {
            "port": env["PORT"],
            "debug": env["DEBUG"],
            "signup_enabled": env["ENABLE_SIGNUP"],
            "dark_mode_enabled": env["ENABLE_DARK_MODE"],
            "max_upload_mb": env["MAX_UPLOAD_SIZE_MB"],
        },
    }


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "healthy", "debug": env["DEBUG"]}


@app.get("/config")
def config():
    """Show all validated config (excluding secrets)."""
    # Filter out sensitive values
    safe_keys = ["PORT", "DEBUG", "HOST", "DATABASE_POOL_SIZE",
                 "JWT_EXPIRY_HOURS", "ENABLE_SIGNUP", "ENABLE_DARK_MODE",
                 "MAX_UPLOAD_SIZE_MB"]
    return {k: env.get(k) for k in safe_keys if k in env}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=env.get("HOST", "0.0.0.0"), port=env["PORT"])
