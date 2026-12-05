
import sqlite3

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "agent_skills_sample.db"
if not DB_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DB_PATH}. See data/README.md.")

connection = sqlite3.connect(str(DB_PATH))
cursor = connection.cursor()

query = """
SELECT
    CASE
        WHEN a.history_fetched = 1 THEN 'History fetched'
        ELSE 'History not fetched'
    END AS history_group,
    COUNT(*) AS records,
    AVG(a.body_chars) AS avg_body_chars,
    AVG(a.has_scripts) AS proportion_with_scripts,
    AVG(a.has_references) AS proportion_with_references,
    AVG(r.stars) AS avg_repo_stars,
    AVG(
        julianday('2026-07-01') - julianday(r.created_at)
    ) AS avg_repo_age_days
FROM artifacts AS a
LEFT JOIN repos AS r
    ON a.repo_full_name = r.full_name
GROUP BY history_group
ORDER BY history_group;
"""

cursor.execute(query)

print("=== HISTORY COVERAGE COMPARISON ===")

for row in cursor.fetchall():
    group, records, body, scripts, refs, stars, age = row

    print(f"\n{group}")
    print(f"Records: {records:,}")
    print(f"Average skill body length: {body:.1f}" if body is not None else "Average skill body length: unavailable")
    print(f"Proportion with scripts: {scripts:.3f}" if scripts is not None else "Proportion with scripts: unavailable")
    print(f"Proportion with references: {refs:.3f}" if refs is not None else "Proportion with references: unavailable")
    print(f"Average repository stars: {stars:.1f}" if stars is not None else "Average repository stars: unavailable")
    print(f"Average repository age (days): {age:.1f}" if age is not None else "Average repository age: unavailable")

connection.close()
