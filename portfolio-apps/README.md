# Application portfolio examples

Companion application samples for the DevOps labs in this repository. Use them as workloads for practising automated testing, container delivery and observability.

| Project | What to explore |
|---|---|
| [TaskFlow API](taskflow-api/) | Python REST API, SQLite persistence, health endpoint, Dockerfile and unit tests |
| [ExpenseLens CLI](expense-lens-cli/) | Python automation, SQLite reporting, CSV export and unit tests |
| [DevMetrics Dashboard](devmetrics-dashboard/) | Static HTML/CSS/JavaScript dashboard with local demo data |

The Python test suites can be run from each project's directory with `python -m unittest discover -s tests -v`. The dashboard can be opened locally using its `index.html`. GitHub Pages is not configured here.

The original [setup guide](GITHUB_SETUP_GUIDE.md), [profile README template](profile-readme/README.md) and nested CI examples are retained for reference when creating standalone repositories. This repository uses a dedicated root [CI workflow](../.github/workflows/portfolio-apps-ci.yml), so no standalone repository setup is required. These are portfolio examples, not employer systems or evidence of production deployments.
