# Contributing to Make It Swift

Keep trial inputs in disposable exports and record results and limitations in the [release checks](docs/RELEASE.md). These rules govern changes to Make It Swift itself. For work inside an iOS app, see the [migration design](docs/ARCHITECTURE.md).

## Propose a change

Open a GitHub issue for substantive work. Describe the problem, a concrete example and how a reviewer could verify the result. Small corrections can skip the issue. Use the [private reporting process](SECURITY.md) for security concerns.

Follow GitHub Flow. Start a short-lived branch from the latest `main`. External contributors may use a fork when available. Use one slash, a lowercase type and a short hyphenated description.

| Change | Pattern | Example |
| --- | --- | --- |
| Substantive | `type/issue-description` | `feat/42-detect-xcode-workspaces` |
| Minor | `type/description` | `docs/fix-typo` |

Keep each PR small enough to revert independently. Use Conventional Commits for every PR title and every commit landing on `main`. Write a type, optional scope and concise summary, as in `docs: clarify migration boundaries`. This format is encouraged for intermediate commits, which may also be informal.

## Review and merge

Open a PR to `main`, link the issue when required and include [local verification](docs/DEVELOPMENT.md), limitations and risks. There is no CI.

1. Use PRs for all changes to established `main`. Never force-push or delete it. Resolve review conversations before merging.
2. Require approval from [the repository owner](.github/CODEOWNERS) on the final diff. New reviewable commits dismiss existing approvals. Agents never approve or merge.
3. GitHub allows the owner to bypass the approval rule when merging a PR. Use this exception only for PRs opened under the owner’s own account, including agent-assisted work. The owner must personally review the final diff, naming and local results and manually squash-merge it. All conversations must still be resolved.
4. A human admin uses **Squash and merge** only, with the validated PR title as the single commit subject. Skip merge commits and rebase merging. Delete the merged topic branch.

For example, a future workspace detection PR could link issue #42, include a sample workspace and regression test, and use `feat(discovery): detect Xcode workspaces` as both PR title and squash subject.

## Releases and fixes

Merging does not trigger a release. Follow the [release gates](docs/ROADMAP.md). Tag authorized releases on `main` by default and use Semantic Versioning after the first stable release.

Use a reviewed `fix/` or `revert/` squash PR to `main` for corrections. If a patch must exclude unreleased changes, branch temporarily from the affected release tag and target that maintenance branch with the fix PR. Apply the same review and verification rules. Tag a new patch only after explicit owner authorization. Bring the fix back to `main` through a reviewed PR where applicable, verify it and retire the maintenance branch. Preserve published tags and history.
