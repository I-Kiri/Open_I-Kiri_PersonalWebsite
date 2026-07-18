# recreate_database.py
"""
body for storing monitoring data into the SQLite3 database
"""

from pathlib import Path
import sqlite3


# ── Connection ────────────────────────────────────────────────────────────────────────────────────────────────────────
def main() -> None:
    # RAW DATA
    db_name_raw = "raw_data"
    db_path = Path(__file__).parent / f"{db_name_raw}.sqlite3"

    conn = sqlite3.connect( db_path )
    cursor = conn.cursor()
    print("Database connection opened")


# ── Obj Creation ──────────────────────────────────────────────────────────────────────────────────────────────────────
    # USERS
    table_name1 = "users"
    cursor.execute(f"DROP TABLE IF EXISTS {table_name1}")
    cursor.execute(f"""
        CREATE TABLE {table_name1} (
              row_id INTEGER PRIMARY KEY AUTOINCREMENT
            , user_id CHAR(64) NOT NULL
        )
    """)
    print("Table successfully recreated:", table_name1)


    # VIEWS_VISITS
    table_name2 = "views_visits"
    cursor.execute(f"DROP TABLE IF EXISTS {table_name2}")
    cursor.execute(f"""
        CREATE TABLE {table_name2} (
              row_id INTEGER PRIMARY KEY AUTOINCREMENT
            , view_name TEXT NOT NULL
            , view_visits INTEGER NOT NULL DEFAULT 0
        )
    """)
    print("Table successfully recreated:", table_name2)


    # USERS_VISITS_PER_VIEW
    table_name3 = "users_visits_per_view"
    cursor.execute(f"DROP TABLE IF EXISTS {table_name3}")
    cursor.execute(f"""
        CREATE TABLE {table_name3} (
              row_id INTEGER PRIMARY KEY AUTOINCREMENT
            , user_id CHAR(64) NOT NULL
            , view_name TEXT NOT NULL
            , view_visits INTEGER NOT NULL DEFAULT 0
        )
    """)
    print("Table successfully recreated:", table_name3)


    # USERS_VISITS_PER_ARTICLE
    table_name4 = "users_visits_per_article"
    cursor.execute(f"DROP TABLE IF EXISTS {table_name4}")
    cursor.execute(f"""
        CREATE TABLE {table_name4} (
              row_id INTEGER PRIMARY KEY AUTOINCREMENT
            , user_id CHAR(64) NOT NULL
            , article_slug TEXT NOT NULL
            , article_visits INTEGER NOT NULL DEFAULT 0
        )
    """)
    print("Table successfully recreated:", table_name4)


    # ARTICLES_UNIQUE_VISITS
    table_name5 = "articles_unique_visits"
    cursor.execute(f"DROP TABLE IF EXISTS {table_name5}")
    cursor.execute(f"""
        CREATE TABLE {table_name5} (
              row_id INTEGER PRIMARY KEY AUTOINCREMENT
            , article_slug TEXT NOT NULL
            , article_unique_visits INTEGER NOT NULL DEFAULT 0
        )
    """)
    print("Table successfully recreated:", table_name5)


    conn.commit()
    conn.close()
    print("Database connection closed")


# ── Main ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    main()
