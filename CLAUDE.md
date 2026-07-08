# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Activate virtual environment (required before running anything)
source venv/bin/activate

# Run the development server (port 5001)
python app.py

# Run all tests
pytest

# Run a single test file
pytest tests/test_auth.py

# Run a single test by name
pytest tests/test_auth.py::test_login_success
```

## Architecture

This is a Flask + SQLite expense-tracking web app called **Spendly**, structured as a course project with incremental implementation steps.

**Entry point:** `app.py` — defines all Flask routes. Many routes are stubs (`"coming in Step N"`) that students fill in progressively.

**Database layer:** `database/db.py` — currently a stub. It should expose three functions:
- `get_db()` — returns a SQLite connection with `row_factory = sqlite3.Row` and `PRAGMA foreign_keys = ON`
- `init_db()` — creates all tables using `CREATE TABLE IF NOT EXISTS`
- `seed_db()` — inserts sample data for development

**Templates:** Jinja2, all extending `templates/base.html`. The base template includes the shared navbar (Sign in / Get started), footer, `static/css/style.css`, and `static/js/main.js`.

**Auth flow (planned):** Register → `/register`, Login → `/login`, Logout → `/logout`. Sessions will be managed via Flask's session mechanism once implemented.

**Expense routes (planned):** CRUD at `/expenses/add`, `/expenses/<id>/edit`, `/expenses/<id>/delete`.

**Currency:** INR (₹) throughout the UI.

The `venv/` directory is local to the project — do not modify it.
