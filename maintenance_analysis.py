
import sqlite3

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "agent_skills_sample.db"
if not DB_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DB_PATH}. See data/README.md.")

conn = sqlite3.connect(str(DB_PATH))
cursor = conn.cursor()

for feature in ["has_scripts", "has_references"]:
    cursor.execute(f"""
        SELECT
            {feature},
            COUNT(*) AS skill_count,
            ROUND(AVG(commit_count), 2) AS avg_commits
        FROM artifacts
        WHERE dedup_primary = 1
          AND history_fetched = 1
          AND commit_count IS NOT NULL
          AND {feature} IS NOT NULL
        GROUP BY {feature}
        ORDER BY {feature}
    """)

    print(f"\nCOMMIT COUNTS BY {feature.upper()}")
    print("-" * 45)

    for value, count, avg in cursor.fetchall():
        label = "Yes" if value == 1 else "No"
        print(f"{label}: {count:,} skills, average {avg} commits")

from scipy.stats import mannwhitneyu

for feature in ["has_scripts", "has_references"]:
    cursor.execute(f"""
        SELECT {feature}, commit_count
        FROM artifacts
        WHERE dedup_primary = 1
          AND history_fetched = 1
          AND commit_count IS NOT NULL
          AND {feature} IS NOT NULL
    """)

    rows = cursor.fetchall()

    without_feature = [
        commits for value, commits in rows if value == 0
    ]
    with_feature = [
        commits for value, commits in rows if value == 1
    ]

    without_feature.sort()
    with_feature.sort()

    def median(values):
        n = len(values)
        mid = n // 2
        if n % 2:
            return values[mid]
        return (values[mid - 1] + values[mid]) / 2

    statistic, p_value = mannwhitneyu(
        with_feature,
        without_feature,
        alternative="two-sided"
    )

    print(f"\nSTATISTICAL TEST: {feature.upper()}")
    print(f"Median without: {median(without_feature)}")
    print(f"Median with: {median(with_feature)}")
    print(f"Mann-Whitney U: {statistic:.1f}")
    print(f"p-value: {p_value:.6g}")


from scipy.stats import spearmanr

cursor.execute("""
    SELECT body_chars, commit_count
    FROM artifacts
    WHERE dedup_primary = 1
      AND history_fetched = 1
      AND body_chars IS NOT NULL
      AND commit_count IS NOT NULL
""")

rows = cursor.fetchall()

lengths = [row[0] for row in rows]
commits = [row[1] for row in rows]

rho, p_value = spearmanr(lengths, commits)

print("\nDOCUMENT LENGTH VS COMMIT COUNT")
print("-" * 45)
print(f"Skills analyzed: {len(rows):,}")
print(f"Spearman correlation (rho): {rho:.4f}")
print(f"p-value: {p_value:.6g}")


cursor.execute("PRAGMA table_info(artifacts)")

print("\nAVAILABLE DATE/TIME COLUMNS")
print("-" * 45)

for column in cursor.fetchall():
    name = column[1]
    if any(term in name.lower() for term in
           ["date", "time", "first", "last", "created", "updated"]):
        print(name)


cursor.execute("""
    SELECT
        COUNT(*) AS total,
        COUNT(first_commit_at) AS first_dates,
        COUNT(last_commit_at) AS last_dates,
        MIN(first_commit_at),
        MAX(last_commit_at)
    FROM artifacts
    WHERE dedup_primary = 1
      AND history_fetched = 1
      AND commit_count IS NOT NULL
""")

total, first_dates, last_dates, earliest, latest = cursor.fetchone()

print("\nCOMMIT DATE COVERAGE")
print("-" * 45)
print(f"Skills analyzed: {total:,}")
print(f"First commit dates available: {first_dates:,}")
print(f"Last commit dates available: {last_dates:,}")
print(f"Earliest first commit: {earliest}")
print(f"Latest last commit: {latest}")

cursor.execute("""
    SELECT first_commit_at, last_commit_at, commit_count
    FROM artifacts
    WHERE dedup_primary = 1
      AND history_fetched = 1
      AND first_commit_at IS NOT NULL
      AND last_commit_at IS NOT NULL
    LIMIT 5
""")

print("\nEXAMPLE COMMIT DATES")
for row in cursor.fetchall():
    print(row)


from datetime import datetime, timezone
from scipy.stats import spearmanr

reference_date = datetime(2026, 7, 23, 9, 41, 24,
                          tzinfo=timezone.utc)

cursor.execute("""
    SELECT first_commit_at, commit_count
    FROM artifacts
    WHERE dedup_primary = 1
      AND history_fetched = 1
      AND first_commit_at IS NOT NULL
      AND commit_count IS NOT NULL
""")

ages = []
commits = []

for first_commit, count in cursor.fetchall():
    first_date = datetime.fromisoformat(
        first_commit.replace("Z", "+00:00")
    )

    age_days = (reference_date - first_date).total_seconds() / 86400

    if age_days >= 0:
        ages.append(age_days)
        commits.append(count)

rho, p_value = spearmanr(ages, commits)

print("\nSKILL AGE VS COMMIT COUNT")
print("-" * 45)
print(f"Skills analyzed: {len(ages):,}")
print(f"Spearman correlation (rho): {rho:.4f}")
print(f"p-value: {p_value:.6g}")



cursor.execute("PRAGMA table_info(artifacts)")

print("\nREPOSITORY IDENTIFIER COLUMNS")
print("-" * 45)

for column in cursor.fetchall():
    name = column[1]
    if "repo" in name.lower():
        print(name)


conn.close()
