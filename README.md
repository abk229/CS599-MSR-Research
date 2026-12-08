# CS599 MSR Research — Reproduction Package

**Study:** *Skill Characteristics and Maintenance Activity of AI Agent Skills on GitHub*

This repository contains the analysis scripts supplied by the author for the completed empirical study. The scripts are organized under `scripts/` and use a single expected database location.

## Dataset

- Dataset: GitSkills Sample
- Version: 1.0.0
- Accessed: October 14, 2026
- Source: https://github.com/giuseppedestefanis/gitskills-sample

Download the sample dataset and place the SQLite database at:

`data/agent_skills_sample.db`

The database itself is not included. Follow the dataset's license and redistribution terms. Do not redistribute the source database unless permitted.

## Requirements

- Python 3.10 or newer recommended
- Dependencies listed in `requirements.txt`

Create an environment and install dependencies:

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install:
```bash
pip install -r requirements.txt
```

## Scripts and purpose

Run commands from the repository root.

| Script | Purpose |
|---|---|
| `scripts/check_duplicates.py` | Counts representative vs. duplicate records and distinct file hashes |
| `scripts/inspect_repository.py` | Compares history availability and repository characteristics |
| `scripts/selection_bias.py` | Reports history coverage by skill location and characteristics by history availability among representative records |
| `scripts/maintenance_analysis.py` | Calculates commit-count group summaries, Mann–Whitney U tests, Spearman correlation, date coverage, and age correlation |
| `scripts/adjusted_analysis.py` | Fits the adjusted negative binomial regression with repository-clustered standard errors |

Commands:

```bash
python scripts/check_duplicates.py
python scripts/inspect_repository.py
python scripts/selection_bias.py
python scripts/maintenance_analysis.py
python scripts/adjusted_analysis.py
```

# Save outputs in the results folder
python scripts/check_duplicates.py > results/check_duplicates_output.txt
python scripts/inspect_repository.py > results/inspect_repository_output.txt
python scripts/selection_bias.py > results/selection_bias_output.txt
python scripts/maintenance_analysis.py > results/maintenance_analysis_output.txt
python scripts/adjusted_analysis.py > results/adjusted_analysis_output.txt


## Analysis definitions reflected in the scripts

- Representative records are selected using `dedup_primary = 1`.
- Records included in commit-count analyses have `history_fetched = 1` and non-null `commit_count`.
- The outcome is `commit_count`, the number of recorded commits associated with a skill file at its repository path.
- Explanatory variables include `body_chars`, `has_scripts`, and `has_references`.
- The adjusted model additionally uses `log1p(age_days)`, where age is calculated from `first_commit_at` to the provisional reference date `2026-07-23T09:41:24Z`.
- The provisional reference date corresponds to the latest recorded commit observed in the analyzed subset; it is not verified as the official dataset collection cutoff.
- The adjusted model clusters standard errors by `repo_full_name`.


## Validation

All five analysis scripts were executed successfully using GitSkills Sample v1.0.0.

The generated outputs are saved in the `results/` directory:

- `check_duplicates_output.txt`
- `inspect_repository_output.txt`
- `selection_bias_output.txt`
- `maintenance_analysis_output.txt`
- `adjusted_analysis_output.txt`

The outputs were checked against the reported results in the paper. The key record counts, statistical tests, correlations, and adjusted regression results matched.

The SQLite database is not included in this repository. Users must download the dataset separately and place it in `data/agent_skills_sample.db`.


## Peer reproduction

Record the independent group's attempt in `docs/peer_reproduction.md`. Include:
- the commit hash/release tested;
- Python and dependency versions;
- exact commands run;
- what succeeded and whether outputs matched;
- errors, ambiguities, and unresolved steps;
- changes made in response to feedback.


## Fixed Version for Submission

**Release:** v1.0.0

**Release URL:**
https://github.com/abk229/CS599-MSR-Research/releases/tag/v1.0.0

