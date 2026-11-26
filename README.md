# Week11 Workflow - CI/CD Demo

A simple Python math utility project used to demonstrate GitHub Actions CI/CD workflows.

## Files

- `math_tool.py` - math utility functions (add, subtract, multiply, divide)
- `test_math_tool.py` - unit tests using pytest
- `requirements.txt` - Python dependencies
- `.github/workflows/main.yml` - GitHub Actions CI workflow

## CI Workflow: "Python Project CI"

The workflow is triggered on:

- **Push** to the `main` branch
- **Pull request** targeting the `main` branch

### Steps

1. Checkout the repository (`actions/checkout@v4`)
2. Set up Python 3.11 (`actions/setup-python@v5`)
3. Install dependencies from `requirements.txt`
4. Run unit tests with `pytest -v`

## Local Testing

```bash
pip install -r requirements.txt
pytest -v
```
