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

## Analysis definitions reflected in the scripts

- Representative records are selected using `dedup_primary = 1`.
- Records included in commit-count analyses have `history_fetched = 1` and non-null `commit_count`.
- The outcome is `commit_count`, the number of recorded commits associated with a skill file at its repository path.
- Explanatory variables include `body_chars`, `has_scripts`, and `has_references`.
- The adjusted model additionally uses `log1p(age_days)`, where age is calculated from `first_commit_at` to the provisional reference date `2026-07-23T09:41:24Z`.
- The provisional reference date corresponds to the latest recorded commit observed in the analyzed subset; it is not verified as the official dataset collection cutoff.
- The adjusted model clusters standard errors by `repo_full_name`.

## Reported outputs

The scripts print their results to the terminal. Capture outputs if needed:

```bash
python scripts/selection_bias.py > results/selection_bias_output.txt
python scripts/maintenance_analysis.py > results/maintenance_analysis_output.txt
python scripts/adjusted_analysis.py > results/adjusted_analysis_output.txt
```

The historical `docs/selection_bias_results_earlier_run.txt` is retained as an earlier output. It contains older full-sample figures and should not be treated as the final paper's representative-record results.

**Important validation note:** The database was not included with the uploaded scripts, so this package has not yet been executed end-to-end in this environment. Before submission, run all five commands against the exact v1.0.0 database and compare outputs with the paper. In particular, confirm that the final selection-bias output matches the table and paragraph in the paper.

## Peer reproduction

Record the independent group's attempt in `docs/peer_reproduction.md`. Include:
- the commit hash/release tested;
- Python and dependency versions;
- exact commands run;
- what succeeded and whether outputs matched;
- errors, ambiguities, and unresolved steps;
- changes made in response to feedback.

## Fixed version for submission

After validating the package, create a GitHub release or record the exact commit hash. Replace this line with the actual identifier:

`Submission commit/release: TO BE ADDED AFTER FINAL VALIDATION`

Do not invent or use a moving branch name such as `main` as the fixed identifier.
