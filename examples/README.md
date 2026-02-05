# env-guard Examples

This directory contains example applications demonstrating how to use env-guard.

## Setup

First, install env-guard in development mode from the project root:

```bash
cd ..
pip install -e ".[dev]"
```

## Examples

### 1. Basic Usage (`basic_usage.py`)

The simplest way to use env-guard - validate and fail fast on startup.

```bash
# Set required environment variables
export PORT=8000 DEBUG=false HOST=localhost
export DATABASE_URL=postgresql://localhost/mydb DATABASE_POOL_SIZE=10
export JWT_SECRET=secret JWT_EXPIRY_HOURS=24
export WEATHER_API_KEY=abc123
export ENABLE_SIGNUP=true ENABLE_DARK_MODE=false MAX_UPLOAD_SIZE_MB=50

# Run the example
python basic_usage.py
```

### 2. Typed Values (`typed_values.py`)

Shows how to get properly typed Python values instead of strings.

```bash
# Set environment variables (same as above)
python typed_values.py
```

### 3. FastAPI Integration (`fastapi_app.py`)

A complete FastAPI app with env-guard validation.

```bash
# Install FastAPI
pip install fastapi uvicorn

# Set environment variables and run
python fastapi_app.py
# or
uvicorn fastapi_app:app --reload
```

### 4. Programmatic Usage (`programmatic_usage.py`)

Demonstrates the lower-level API for custom validation scenarios.

```bash
python programmatic_usage.py
```

## Testing Failure Scenarios

To see what happens when validation fails, unset a required variable:

```bash
unset DATABASE_URL
python basic_usage.py
```

You'll see a colorized error report showing which variables are missing or have wrong types.
