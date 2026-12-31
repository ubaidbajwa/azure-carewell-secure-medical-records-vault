# Contribution workflow

1. Start from the latest `main` branch.
2. Create a short-lived branch (`docs/topic`, `fix/topic`).
3. Make focused commits, such as `docs: clarify private DNS validation`.
4. Open a pull request with a summary, evidence and validation notes.
5. Review the diff, ensure checks pass, then merge the PR. Never push directly to main.
6. Remove the feature branch after merge.

Before committing, verify that screenshots are sanitized and no credentials or real records are included. The full raw evidence and editable report remain outside GitHub. Do not use real patient data.

Run locally: `python scripts/check_repository.py`. On GitHub, the repository checks workflow runs on pushes and pull requests. Native branch enforcement depends on the GitHub plan.
