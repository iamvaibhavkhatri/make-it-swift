# Make It Swift

Migrate an Objective-C or UIKit screen, feature or entire iOS app to Swift and SwiftUI with Codex or Claude Code.

## Install once

Run this from any directory with Git and Node.js 22.20.0 or later. It installs all three skills for **Codex and Claude Code** across projects. The command skips confirmations, so back up any customized copies with the same names first.

```sh
npx --yes skills@1.12.2 add iamvaibhavkhatri/make-it-swift -g -a codex claude-code --copy -y
```

This installs the current default branch. See [verification and limitations](docs/RELEASE.md) before migrating an app.

## Try a migration in an app checkout

Open your iOS app in a **new Codex or Claude Code session** and say:

> Make it Swift

Select a screen first or describe the scope when asked. For a more specific request, try one of these prompts.

- **Screen** — “Migrate LoginViewController.m to SwiftUI. Preserve its caller, secure password field and delegate callbacks.”
- **Feature** — “Convert login, registration and password recovery in App/Auth and the team password rule in Team. Keep the vendor SDK unchanged.”
- **Whole app** — “Migrate the entire LoginSample app defined by project.yml. Convert navigation, retire bridges and verify Swift 6 per target.”
- **Resume** — “Resume my previous Make It Swift migration and recheck stale results.”

If the host does not select the skill automatically, start the prompt with `$make-it-swift` in Codex or `/make-it-swift` in Claude Code. Check the scope before authorizing edits.

Use a trusted Git checkout with a committed HEAD. Have Xcode, a suitable simulator and your project dependencies and generator ready for verification. A clean checkout uses a new branch. With local changes, the skill requests a sibling worktree from HEAD and leaves your edits in place. Keep the checkouts and Git metadata for [recovery](skills/make-it-swift/recovery.md).

<details>
<summary>One host, updates, removal and offline installation</summary>

For one host, keep only `codex` or `claude-code` after `-a`. The [skills CLI](https://github.com/vercel-labs/skills) copies the skills into `~/.agents/skills/` for Codex and `~/.claude/skills/` for Claude Code by default. Other agents that read the shared directory may discover them too. Set `DISABLE_TELEMETRY=1` to disable CLI usage telemetry and remote audit requests.

To update, finish active migrations, back up customizations and rerun the command. To uninstall, move only the installed `make-it-swift`, `swift-quality` and `swiftui-quality` folders out of the skills directories. Restart the host after changes.

If you already have a local source copy, run `python3 install.py` from its root to install offline. This [fallback](install.py) leaves identical copies in place and stops on conflicts. It also accepts `--host codex` or `--host claude`.

</details>

## Choose a skill

For a migration, start with Make It Swift. It reads both quality skills before implementation and reviews the result with them. For an existing Swift or SwiftUI project, use either quality skill directly. Keep the three directories together under `skills/` so the migration instructions can find their siblings.

| Skill | Example request |
| --- | --- |
| [Make It Swift](skills/make-it-swift/SKILL.md) | Migrate LoginViewController.m to SwiftUI and preserve its callers. |
| [Swift Quality](skills/swift-quality/SKILL.md) | Review my sign-in logic for error handling and Swift 6 concurrency. Leave files unchanged. |
| [SwiftUI Quality](skills/swiftui-quality/SKILL.md) | Refactor this form using our existing controls and explain any new views. |

## What is in this repository?

Only the three folders under `skills/` are installed. Each `SKILL.md` tells the host how to work. The `agents/` files describe the skills in Codex. The migration skill also includes the recovery guide and Python checkpoint helper.

The remaining files support development and review. `Samples/` contains iOS fixtures, `tests/` checks the tooling, and `docs/` contains design decisions, verification evidence and [release checks](docs/RELEASE.md). `AGENTS.md` and `CLAUDE.md` guide agents working on this tool. `.github/` holds issue and pull request templates. None of these files need to go into your app.

## Explore the project

- [Architecture](docs/ARCHITECTURE.md) describes the planned workflow, compatibility and migration boundaries.
- [Roadmap](docs/ROADMAP.md) defines the evidence needed for the first stable release.
- [Development](docs/DEVELOPMENT.md) explains what contributors can check today.
- [Contributing](CONTRIBUTING.md) covers branches, review and releases for this repository.
- [Authentication fixture](Samples/AuthSample/README.md) covers registration and recovery in a standalone export.
- [Security](SECURITY.md) explains how to report sensitive issues privately.
- [Changelog](CHANGELOG.md) tracks actual changes.

## License

[MIT](LICENSE)
