import sqlite3

from werkzeug.security import generate_password_hash

DB_PATH = "spendly.db"


def get_db():
    """Return a SQLite connection with row_factory and foreign keys enabled."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Create all tables using CREATE TABLE IF NOT EXISTS. Safe to call multiple times."""
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            name          TEXT    NOT NULL,
            email         TEXT    UNIQUE NOT NULL,
            password_hash TEXT    NOT NULL,
            created_at    TEXT    DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS expenses (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id     INTEGER NOT NULL REFERENCES users(id),
            amount      REAL    NOT NULL,
            category    TEXT    NOT NULL,
            date        TEXT    NOT NULL,
            description TEXT,
            created_at  TEXT    DEFAULT (datetime('now'))
        );
    """)
    conn.commit()
    conn.close()


def seed_db():
    """Insert demo data only once. Returns early if users table already has data."""
    conn = get_db()

    row = conn.execute("SELECT COUNT(*) FROM users").fetchone()
    if row[0] > 0:
        conn.close()
        return

    # Insert demo user
    conn.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        ("Demo User", "demo@spendly.com", generate_password_hash("demo123", method="pbkdf2:sha256")),
    )
    conn.commit()

    user_id = conn.execute("SELECT id FROM users WHERE email = ?", ("demo@spendly.com",)).fetchone()[0]

    # 8 sample expenses covering all 7 categories, dates in current month (July 2026)
    expenses = [
        (user_id, 450.00,  "Food",          "2026-07-01", "Grocery shopping"),
        (user_id, 120.00,  "Transport",     "2026-07-02", "Metro monthly pass"),
        (user_id, 1800.00, "Bills",         "2026-07-03", "Electricity bill"),
        (user_id, 600.00,  "Health",        "2026-07-05", "Pharmacy"),
        (user_id, 350.00,  "Entertainment", "2026-07-07", "Movie tickets"),
        (user_id, 2200.00, "Shopping",      "2026-07-10", "New shoes"),
        (user_id, 180.00,  "Other",         "2026-07-12", "Miscellaneous"),
        (user_id, 320.00,  "Food",          "2026-07-15", "Restaurant dinner"),
    ]

    conn.executemany(
        "INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)",
        expenses,
    )
    conn.commit()
    conn.close()
