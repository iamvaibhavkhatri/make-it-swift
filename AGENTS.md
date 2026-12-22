# Working on Make It Swift

These instructions govern contributions to the tool itself. The app migration workflow in [Architecture](docs/ARCHITECTURE.md) is a product design. Do not run it against this repository.

- Keep changes within the requested scope. Test migrations only in disposable standalone app exports. Never include private app data, credentials or local checkpoints.
- Inspect the branch and working tree first. Preserve existing edits and keep unrelated changes out of your work. Follow [Contributing](CONTRIBUTING.md) for branch names, PR titles and review.
- Read only the relevant guides. Describe unbuilt behavior as planned. Add commands, compatibility claims and measurements only when verified. Keep private planning material and local paths out of examples.
- Follow [Development](docs/DEVELOPMENT.md) for local checks. Report changed files, results, skipped checks and unresolved questions.
- Leave changes local and uncommitted unless instructed otherwise. Agents never approve or merge PRs. A merge does not authorize tagging or publication. Wait for a separate explicit owner request before release.

Keep shared agent guidance here so both hosts use the same rules.
