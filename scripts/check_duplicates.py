
import sqlite3

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "agent_skills_sample.db"
if not DB_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DB_PATH}. See data/README.md.")

conn = sqlite3.connect(str(DB_PATH))
cursor = conn.cursor()

cursor.execute("""
    SELECT
        dedup_primary,
        COUNT(*) AS total,
        SUM(CASE WHEN history_fetched = 1 THEN 1 ELSE 0 END)
            AS histories
    FROM artifacts
    GROUP BY dedup_primary
    ORDER BY dedup_primary DESC
""")

print("HISTORY AVAILABILITY BY REPRESENTATIVE STATUS")
print("-" * 55)

for primary, total, histories in cursor.fetchall():
    print(f"dedup_primary = {primary}")
    print(f"  Total records: {total:,}")
    print(f"  Histories available: {histories:,}")

cursor.execute("""
    SELECT
        COUNT(*) AS total,
        COUNT(DISTINCT file_sha) AS unique_contents
    FROM artifacts
""")

total, unique_contents = cursor.fetchone()

print("\nCONTENT DUPLICATION")
print(f"Total records: {total:,}")
print(f"Distinct file hashes: {unique_contents:,}")

conn.close()
