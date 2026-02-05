# env-guard - Complete Setup & Publishing Guide

## What You Have

A **complete, publish-ready** Python library for zero-config environment validation!

## Project Structure

```
env-guard/
├── src/env_guard/
│   ├── __init__.py              # Public API & CLI
│   └── validator.py             # Core validation engine
├── tests/
│   └── test_validator.py        # Comprehensive test suite (30+ tests)
├── examples/
│   ├── basic_usage.py           # Simple validation
│   ├── typed_values.py          # Get typed values
│   ├── fastapi_app.py           # FastAPI integration
│   └── programmatic_usage.py    # Advanced usage
├── .github/workflows/
│   ├── ci.yml                   # Automated testing
│   └── publish.yml              # PyPI publishing with OIDC
├── pyproject.toml               # Modern build config
├── README.md                    # Comprehensive docs
├── LICENSE                      # MIT License
└── .gitignore                   # Python gitignore

```

## Quick Start

### 1. Test Locally

```bash
# Run the quick test
python test_quick.py

# Run the full test suite (after installing pytest)
pip install pytest pytest-cov
pytest tests/ -v

# Try the examples
python examples/basic_usage.py
```

### 2. Install in Dev Mode

```bash
# Install with dev dependencies
pip install -e ".[dev]"

# Or just the package
pip install -e .

# With rich support for colorized output
pip install -e ".[rich]"
```

### 3. Use the CLI

```bash
# Validate against .env.example in current directory
env-guard

# Specify a different example file
env-guard -e config/.env.example

# Quiet mode (only errors)
env-guard -q
```

## How It Works

### 1. Create a .env.example file

```bash
# .env.example
PORT=8000
DEBUG=false
DATABASE_URL=postgresql://localhost/myapp
API_KEY=your-secret-key
TIMEOUT=5.5
OPTIONAL_FEATURE=true  # optional
```

### 2. Validate in your Python code

**Option A: Fail fast (recommended for startup)**
```python
from env_guard import validate_env

# Validates and exits with code 1 on failure
validate_env()
```

**Option B: Get typed values**
```python
from env_guard import validate

# Returns dict with typed values
env = validate()

print(env["PORT"])      # 8000 (int, not str!)
print(env["DEBUG"])     # False (bool)
print(env["TIMEOUT"])   # 5.5 (float)
```

## Type Inference

env-guard automatically infers types from example values:

| Example Value | Inferred Type | Python Type |
|---------------|---------------|-------------|
| `8000` | integer | `int` |
| `3.14` | float | `float` |
| `true`, `false` | boolean | `bool` |
| Everything else | string | `str` |

## Publishing to PyPI

### Prerequisites

1. **Create a PyPI account**: https://pypi.org/account/register/
2. **Set up Trusted Publishing** (recommended - no API tokens needed):
   - Go to https://pypi.org/manage/account/publishing/
   - Add a new publisher
   - Repository: `yourusername/env-guard`
   - Workflow: `publish.yml`
   - Environment: `pypi`

### Steps to Publish

#### Step 1: Update pyproject.toml

Replace the placeholder values:

```toml
[project]
name = "env-guard"
# ... other fields ...
authors = [
    { name = "Your Name", email = "your.email@example.com" }
]

[project.urls]
Homepage = "https://github.com/yourusername/env-guard"
Repository = "https://github.com/yourusername/env-guard"
Issues = "https://github.com/yourusername/env-guard/issues"
```

#### Step 2: Build the Package

```bash
# Install build tools
pip install build twine

# Build the distribution
python -m build

# Check the build
twine check dist/*

# Test upload to TestPyPI (optional)
twine upload --repository testpypi dist/*
```

#### Step 3: Create a GitHub Repository

```bash
# Initialize git (if not already done)
git init
git add .
git commit -m "Initial commit: env-guard v0.1.0"

# Create repo on GitHub, then:
git remote add origin https://github.com/yourusername/env-guard.git
git branch -M main
git push -u origin main
```

#### Step 4: Create a Release

1. Go to your GitHub repo
2. Click "Releases" → "Create a new release"
3. Tag: `v0.1.0`
4. Title: `v0.1.0 - Initial Release`
5. Description: Copy from README.md features section
6. Click "Publish release"

The GitHub Action will automatically:
- Run tests on Python 3.9-3.13
- Build the package
- Publish to TestPyPI
- Publish to PyPI

#### Step 5: Verify Installation

```bash
# Wait a few minutes, then:
pip install env-guard

# Or with rich support:
pip install env-guard[rich]
```

## Manual Publishing (Alternative)

If you prefer API tokens over Trusted Publishing:

```bash
# Get your API token from https://pypi.org/manage/account/token/

# Upload to PyPI
twine upload dist/*
# Enter __token__ as username
# Enter your token as password
```

## Running Tests

```bash
# Run all tests
pytest

# With coverage
pytest --cov=env_guard --cov-report=html

# Open coverage report
# Windows: start htmlcov/index.html
# Linux/Mac: open htmlcov/index.html
```

## Development Workflow

```bash
# Install in editable mode with dev dependencies
pip install -e ".[dev]"

# Run tests before committing
pytest

# Format code (if using ruff)
ruff format .

# Lint code
ruff check .

# Build
python -m build
```

## CI/CD Features

### Continuous Integration ([.github/workflows/ci.yml](.github/workflows/ci.yml))
- Runs on every push and PR
- Tests on Python 3.9, 3.10, 3.11, 3.12, 3.13
- Tests on Ubuntu, Windows, and macOS
- Linting with Ruff
- Coverage reporting to Codecov

### Publishing ([.github/workflows/publish.yml](.github/workflows/publish.yml))
- Triggered on GitHub Releases
- Tests before publishing
- Publishes to TestPyPI first
- Then publishes to PyPI
- Uses Trusted Publishing (OIDC) - no tokens needed!

## Key Features

1. **Zero Configuration** - No schema definition needed
2. **Type Inference** - Automatically detects int, float, bool, str
3. **Optional Variables** - Mark with `# optional` comment
4. **Beautiful Errors** - Grouped, colorized error reports
5. **Rich Support** - Optional fancy tables with `pip install env-guard[rich]`
6. **CLI Tool** - Command-line validation with `env-guard`
7. **Type Coercion** - Get Python types, not strings
8. **Fail Fast** - Exit with code 1 on validation failure
9. **Well Tested** - 30+ tests with comprehensive coverage
10. **Modern Build** - Uses Hatchling and pyproject.toml

## Comparison with Other Libraries

| Feature | env-guard | pydantic-settings | environs |
|---------|-----------|-------------------|----------|
| Zero config | ✅ | ❌ | ❌ |
| Type inference | ✅ | ❌ | ❌ |
| Single source of truth | ✅ | ❌ | ❌ |
| Grouped errors | ✅ | ❌ | ❌ |
| Minimal dependencies | ✅ | ❌ | ❌ |
| Complex validation | ❌ | ✅ | ✅ |

## Next Steps

1. **Customize** the pyproject.toml with your info
2. **Update** the LICENSE with your name (currently "Your Name")
3. **Test** locally: `python test_quick.py`
4. **Create** a GitHub repository
5. **Set up** Trusted Publishing on PyPI
6. **Create** a release on GitHub
7. **Watch** the magic happen!

## Support

- Report bugs: https://github.com/yourusername/env-guard/issues
- Documentation: [README.md](README.md)
- Examples: [examples/](examples/)

## License

MIT License - See [LICENSE](LICENSE) for details
