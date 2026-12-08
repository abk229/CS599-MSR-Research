
import sqlite3
import numpy as np
import pandas as pd
import statsmodels.api as sm
from pathlib import Path

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "agent_skills_sample.db"

if not DB_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DB_PATH}. See data/README.md."
    )

conn = sqlite3.connect(str(DB_PATH))

df = pd.read_sql_query("""
    SELECT
        repo_full_name,
        body_chars,
        has_scripts,
        has_references,
        commit_count,
        first_commit_at
    FROM artifacts
    WHERE dedup_primary = 1
      AND history_fetched = 1
      AND commit_count IS NOT NULL
""", conn)

conn.close()

# Provisional observation date
reference_date = pd.Timestamp(
    "2026-07-23T09:41:24Z"
)

df["first_commit_at"] = pd.to_datetime(
    df["first_commit_at"], utc=True
)

df["age_days"] = (
    reference_date - df["first_commit_at"]
).dt.total_seconds() / 86400

# Remove records missing required values
df = df.dropna(subset=[
    "repo_full_name",
    "body_chars",
    "has_scripts",
    "has_references",
    "commit_count",
    "age_days"
])

df = df[df["age_days"] >= 0].copy()

# Scale length for easier interpretation
df["length_1000"] = df["body_chars"] / 1000

# Log-transform age because its distribution may be skewed
df["log_age"] = np.log1p(df["age_days"])

X = df[[
    "length_1000",
    "has_scripts",
    "has_references",
    "log_age"
]]

X = sm.add_constant(X)
y = df["commit_count"]

# Estimate negative binomial dispersion rather than fixing it
model = sm.NegativeBinomial(y, X)

results = model.fit(
    disp=False,
    maxiter=500,
    cov_type="cluster",
    cov_kwds={
        "groups": df["repo_full_name"]
    }
)

print("\nADJUSTED NEGATIVE BINOMIAL REGRESSION")
print("-" * 55)
print(f"Skills analyzed: {len(df):,}")
print(f"Repositories: {df['repo_full_name'].nunique():,}")
print(results.summary())

print("\nINCIDENCE RATE RATIOS")
print("-" * 55)

for variable in [
    "length_1000",
    "has_scripts",
    "has_references",
    "log_age"
]:
    irr = np.exp(results.params[variable])
    p = results.pvalues[variable]

    print(
        f"{variable}: IRR = {irr:.3f}, "
        f"p = {p:.6g}"
    )
