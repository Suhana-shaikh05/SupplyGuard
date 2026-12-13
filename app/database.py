
import sqlite3
import os
import json
from datetime import datetime


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_db_connection(app):

    database_path = app.config.get("DATABASE")

    if not database_path:
        database_path = os.path.join(
            app.instance_path,
            "supplyguard.db"
        )

    database_directory = os.path.dirname(database_path)

    if database_directory:
        os.makedirs(database_directory, exist_ok=True)

    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row

    return connection


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

def init_db(app):

    connection = get_db_connection(app)

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                filename TEXT NOT NULL,
                total_packages INTEGER DEFAULT 0,
                high_risk INTEGER DEFAULT 0,
                medium_risk INTEGER DEFAULT 0,
                low_risk INTEGER DEFAULT 0,
                safe INTEGER DEFAULT 0,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        # Detect existing scan columns.
        scan_columns = {
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(scans)"
            ).fetchall()
        }

        if "user_id" not in scan_columns:
            connection.execute("""
                ALTER TABLE scans
                ADD COLUMN user_id INTEGER
            """)

        if "created_at" not in scan_columns:
            connection.execute("""
                ALTER TABLE scans
                ADD COLUMN created_at TEXT
            """)

            if "scanned_at" in scan_columns:
                connection.execute("""
                    UPDATE scans
                    SET created_at = scanned_at
                    WHERE created_at IS NULL
                """)

        if "scanned_at" not in scan_columns:
            connection.execute("""
                ALTER TABLE scans
                ADD COLUMN scanned_at TEXT
            """)

            connection.execute("""
                UPDATE scans
                SET scanned_at = created_at
                WHERE scanned_at IS NULL
            """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_scans_user_id
            ON scans(user_id)
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_scans_created_at
            ON scans(created_at)
        """)

        # Security activity history.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS security_activities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                module TEXT NOT NULL,
                activity TEXT NOT NULL,
                status TEXT NOT NULL,
                summary TEXT,
                details TEXT,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_activity_user_module
            ON security_activities(user_id, module, id)
        """)

        connection.commit()

    finally:
        connection.close()


# ==========================================
# USER MANAGEMENT
# ==========================================

def create_user(app, username, email, password):

    connection = get_db_connection(app)

    try:
        cursor = connection.execute("""
            INSERT INTO users (
                username,
                email,
                password,
                created_at
            )
            VALUES (?, ?, ?, ?)
        """, (
            username,
            email,
            password,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def get_user_by_email(app, email):

    connection = get_db_connection(app)

    try:
        user = connection.execute("""
            SELECT *
            FROM users
            WHERE email = ?
        """, (email,)).fetchone()

        return dict(user) if user else None

    finally:
        connection.close()


def get_user_by_id(app, user_id):

    connection = get_db_connection(app)

    try:
        user = connection.execute("""
            SELECT *
            FROM users
            WHERE id = ?
        """, (user_id,)).fetchone()

        return dict(user) if user else None

    finally:
        connection.close()


# ==========================================
# ASSIGN OLD SCANS
# ==========================================

def assign_old_scans_to_user(app, user_id):

    connection = get_db_connection(app)

    try:
        connection.execute("""
            UPDATE scans
            SET user_id = ?
            WHERE user_id IS NULL
        """, (user_id,))

        connection.commit()

    finally:
        connection.close()


# ==========================================
# DEPENDENCY SCANNER
# ==========================================

def save_scan(app, user_id, filename, scan_results):

    connection = get_db_connection(app)

    try:
        results = scan_results.get("results", [])

        high = sum(
            1 for item in results
            if str(item.get("risk_level", "")).lower() == "high"
        )

        medium = sum(
            1 for item in results
            if str(item.get("risk_level", "")).lower() == "medium"
        )

        low = sum(
            1 for item in results
            if str(item.get("risk_level", "")).lower() == "low"
        )

        safe = sum(
            1 for item in results
            if str(item.get("risk_level", "")).lower() == "safe"
        )

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        existing_columns = {
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(scans)"
            ).fetchall()
        }

        columns = [
            "user_id",
            "filename",
            "total_packages",
            "high_risk",
            "medium_risk",
            "low_risk",
            "safe"
        ]

        values = [
            user_id,
            filename,
            scan_results.get("total_packages", len(results)),
            high,
            medium,
            low,
            safe
        ]

        if "scanned_at" in existing_columns:
            columns.append("scanned_at")
            values.append(timestamp)

        if "created_at" in existing_columns:
            columns.append("created_at")
            values.append(timestamp)

        placeholders = ", ".join(["?"] * len(values))
        column_names = ", ".join(columns)

        connection.execute(
            f"""
            INSERT INTO scans ({column_names})
            VALUES ({placeholders})
            """,
            values
        )

        connection.commit()

    finally:
        connection.close()


# ==========================================
# DASHBOARD STATISTICS AND FULL SCAN HISTORY
# ==========================================

def get_dashboard_stats(app, user_id):

    connection = get_db_connection(app)

    try:
        # Overall totals from every saved scan.
        totals = connection.execute("""
            SELECT
                COUNT(*) AS total_scans,
                COALESCE(SUM(total_packages), 0) AS total_packages
            FROM scans
            WHERE user_id = ?
        """, (user_id,)).fetchone()

        # Risk totals across all saved scans.
        risk_totals = connection.execute("""
            SELECT
                COALESCE(SUM(high_risk), 0) AS high_risk,
                COALESCE(SUM(medium_risk), 0) AS medium_risk,
                COALESCE(SUM(low_risk), 0) AS low_risk,
                COALESCE(SUM(safe), 0) AS safe
            FROM scans
            WHERE user_id = ?
        """, (user_id,)).fetchone()

        # Latest five scans for the activity table.
        recent_scans = connection.execute("""
            SELECT *
            FROM scans
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT 5
        """, (user_id,)).fetchall()

        # ALL scan history grouped by date.
        # This data powers the dashboard's historical trend chart.
        scan_history = connection.execute("""
            SELECT
                substr(
                    COALESCE(
                        NULLIF(created_at, ''),
                        scanned_at
                    ),
                    1,
                    10
                ) AS scan_date,

                COUNT(*) AS scan_count,

                COALESCE(SUM(total_packages), 0)
                    AS package_count,

                COALESCE(SUM(high_risk), 0)
                    AS high_risk,

                COALESCE(SUM(medium_risk), 0)
                    AS medium_risk,

                COALESCE(SUM(low_risk), 0)
                    AS low_risk

            FROM scans

            WHERE user_id = ?

            GROUP BY scan_date

            ORDER BY scan_date ASC
        """, (user_id,)).fetchall()

        return {
            "total_scans": totals["total_scans"],
            "total_packages": totals["total_packages"],

            "high_risk": risk_totals["high_risk"],
            "medium_risk": risk_totals["medium_risk"],
            "low_risk": risk_totals["low_risk"],
            "safe": risk_totals["safe"],

            "recent_scans": [
                dict(scan) for scan in recent_scans
            ],

            # Full historical data, not just the latest 7 days.
            "scan_history": [
                dict(day) for day in scan_history
            ]
        }

    finally:
        connection.close()


# ==========================================
# SAVE SECURITY MODULE ACTIVITY
# ==========================================

def save_security_activity(
    app,
    user_id,
    module,
    activity,
    status,
    summary,
    details=None
):

    connection = get_db_connection(app)

    try:
        connection.execute("""
            INSERT INTO security_activities (
                user_id,
                module,
                activity,
                status,
                summary,
                details,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            module,
            activity,
            status,
            summary,
            json.dumps(details or {}),
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        connection.commit()

    finally:
        connection.close()


# ==========================================
# GET LATEST RESULT FROM EACH MODULE
# ==========================================

def get_latest_module_activities(app, user_id):

    modules = [
        "Dependency Scanner",
        "Integrity Checker",
        "SBOM Manager",
        "Attack Simulator",
        "Security Report"
    ]

    connection = get_db_connection(app)

    try:
        latest_results = {}

        for module in modules:

            result = connection.execute("""
                SELECT *
                FROM security_activities
                WHERE user_id = ? AND module = ?
                ORDER BY id DESC
                LIMIT 1
            """, (user_id, module)).fetchone()

            if result:

                activity = dict(result)

                try:
                    details = activity.get("details") or "{}"

                    if isinstance(details, str):
                        activity["details"] = json.loads(details)

                    elif not isinstance(details, dict):
                        activity["details"] = {}

                except (TypeError, ValueError):
                    activity["details"] = {}

                latest_results[module] = activity

            else:
                latest_results[module] = None

        return latest_results

    finally:
        connection.close()
