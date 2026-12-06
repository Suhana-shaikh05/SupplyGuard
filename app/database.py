
import sqlite3
import os
from datetime import datetime


def get_db_connection(app):
    os.makedirs(app.instance_path, exist_ok=True)

    database_path = os.path.join(
        app.instance_path,
        "supplyguard.db"
    )

    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def init_db(app):
    connection = get_db_connection(app)

    try:
        # Users table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        # Scan history table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                filename TEXT NOT NULL,
                scanned_at TEXT NOT NULL,
                total_packages INTEGER DEFAULT 0,
                high_risk INTEGER DEFAULT 0,
                medium_risk INTEGER DEFAULT 0,
                low_risk INTEGER DEFAULT 0,
                safe INTEGER DEFAULT 0,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        # Migrate older databases
        columns = connection.execute(
            "PRAGMA table_info(scans)"
        ).fetchall()

        column_names = [
            column["name"] for column in columns
        ]

        if "user_id" not in column_names:
            connection.execute("""
                ALTER TABLE scans
                ADD COLUMN user_id INTEGER
                REFERENCES users(id)
            """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_scans_user_id
            ON scans(user_id)
        """)

        connection.commit()

    finally:
        connection.close()


# ==========================================
# USER MANAGEMENT
# ==========================================

def create_user(app, username, email, password_hash):
    connection = get_db_connection(app)

    try:
        connection.execute("""
            INSERT INTO users (
                username,
                email,
                password_hash,
                created_at
            )
            VALUES (?, ?, ?, ?)
        """, (
            username,
            email,
            password_hash,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


def get_user_by_email(app, email):
    connection = get_db_connection(app)

    try:
        return connection.execute("""
            SELECT *
            FROM users
            WHERE email = ?
        """, (email,)).fetchone()

    finally:
        connection.close()


def get_user_by_id(app, user_id):
    connection = get_db_connection(app)

    try:
        return connection.execute("""
            SELECT id, username, email, created_at
            FROM users
            WHERE id = ?
        """, (user_id,)).fetchone()

    finally:
        connection.close()


# ==========================================
# OLD SCAN HISTORY RESTORATION
# ==========================================

def assign_old_scans_to_user(app, user_id):
    """
    Assign previously unowned scans to the
    selected main account.

    Existing scan results are not changed.
    """

    connection = get_db_connection(app)

    try:
        cursor = connection.execute("""
            UPDATE scans
            SET user_id = ?
            WHERE user_id IS NULL
        """, (user_id,))

        connection.commit()

        return cursor.rowcount

    finally:
        connection.close()


# ==========================================
# SAVE SCAN
# ==========================================

def save_scan(app, user_id, filename, scan_results):

    results = scan_results.get("results", [])

    high = sum(
        1 for item in results
        if item.get("risk_level") == "High"
    )

    medium = sum(
        1 for item in results
        if item.get("risk_level") == "Medium"
    )

    low = sum(
        1 for item in results
        if item.get("risk_level") == "Low"
    )

    safe = sum(
        1 for item in results
        if item.get("risk_level") == "Safe"
    )

    connection = get_db_connection(app)

    try:
        connection.execute("""
            INSERT INTO scans (
                user_id,
                filename,
                scanned_at,
                total_packages,
                high_risk,
                medium_risk,
                low_risk,
                safe
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            filename,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            scan_results.get("total_packages", len(results)),
            high,
            medium,
            low,
            safe
        ))

        connection.commit()

    finally:
        connection.close()


# ==========================================
# DASHBOARD STATISTICS
# ==========================================

def get_dashboard_stats(app, user_id):

    connection = get_db_connection(app)

    try:
        stats = connection.execute("""
            SELECT
                COUNT(*) AS total_scans,
                COALESCE(SUM(total_packages), 0) AS total_packages,
                COALESCE(SUM(high_risk), 0) AS high_risk,
                COALESCE(SUM(medium_risk), 0) AS medium_risk,
                COALESCE(SUM(low_risk), 0) AS low_risk,
                COALESCE(SUM(safe), 0) AS safe
            FROM scans
            WHERE user_id = ?
        """, (user_id,)).fetchone()

        recent_scans = connection.execute("""
            SELECT *
            FROM scans
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT 5
        """, (user_id,)).fetchall()

        return {
            "total_scans": stats["total_scans"],
            "total_packages": stats["total_packages"],
            "high_risk": stats["high_risk"],
            "medium_risk": stats["medium_risk"],
            "low_risk": stats["low_risk"],
            "safe": stats["safe"],
            "recent_scans": recent_scans
        }

    finally:
        connection.close()
