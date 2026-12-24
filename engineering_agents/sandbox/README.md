# Simple Login Screen

A simple login screen for a web application built with Gradio.

## Files

- `backend.py` — validation logic (pure Python, no Gradio).
- `app.py` — Gradio UI assembly.
- `test_backend.py` — unit tests for the backend.
- `pyproject.toml` — UV project configuration.

## Setup and run

Install dependencies with uv:

```
uv sync
```

Run the app:

```
uv run app.py
```

Run the tests:

```
uv run python -m unittest test_backend -v
```
