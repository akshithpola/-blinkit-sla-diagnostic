
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "blinkit_sla.db"

if len(sys.argv) != 2:
    raise SystemExit("Usage: python run_sql.py filename.sql")

sql_file = ROOT / sys.argv[1]

with sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True) as conn:
    buffer = ""
    query_number = 0

    for line in sql_file.read_text(encoding="utf-8").splitlines():
        buffer += line + "\n"

        if sqlite3.complete_statement(buffer):
            query_number += 1
            print(f"\n--- Query {query_number} ---")

            cursor = conn.execute(buffer)
            rows = cursor.fetchall()

            if cursor.description:
                print(" | ".join(col[0] for col in cursor.description))

            for row in rows[:20]:
                print(" | ".join(str(value) for value in row))

            print(f"Total rows returned: {len(rows)}")

            if len(rows) > 20:
                print("Only the first 20 rows are displayed.")

            buffer = ""
