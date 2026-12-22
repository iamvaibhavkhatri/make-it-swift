# Make It Swift

Make It Swift is a project for developers moving iOS apps from Objective-C and UIKit to Swift 6 and SwiftUI with Claude Code or Codex.

**Status** — Local workflows cover a screen, a feature or a whole app. There is no published release.

## Choose a skill

For a migration, start with Make It Swift. It reads both quality skills before implementation and reviews the result with them. For an existing Swift or SwiftUI project, use either quality skill directly. Keep the three directories together under `skills/` so the migration instructions can find their siblings.

| Skill | Example request |
| --- | --- |
| [Make It Swift](skills/make-it-swift/SKILL.md) | Migrate LoginViewController.m to SwiftUI and preserve its callers. |
| [Swift Quality](skills/swift-quality/SKILL.md) | Review my sign-in logic for error handling and Swift 6 concurrency. Leave files unchanged. |
| [SwiftUI Quality](skills/swiftui-quality/SKILL.md) | Refactor this form using our existing controls and explain any new views. |

In Claude Code or Codex, open the target app and point the host at the chosen SKILL.md file. For example, “Read and follow `<skill-directory>/swiftui-quality/SKILL.md`. Review the login form without editing it.”

## Try a migration in an app checkout

Start Claude Code or Codex in the iOS app repository. Give the host read access to all three skill directories and permission to work in the app and create a sibling worktree. Use Python 3, Git, the app’s dependencies and project generator if applicable, Xcode with Swift 6 support and a simulator suitable for the app’s tests.

Point the host directly at the file, substituting its accessible path and the screen you want to replace.

> Read and follow `<skill-directory>/make-it-swift/SKILL.md`. Make `LoginViewController.m` Swift. Preserve the original route and callbacks. Leave changes uncommitted for review.

For a feature, name the routes, shared code and boundaries. The skill records one checkpoint for the selected paths and uses both quality reviews across the feature.

> Read and follow `<skill-directory>/make-it-swift/SKILL.md`. Convert login, registration and password recovery in App/Auth and the team password rule in Team. Reuse the home page controls, preserve the caller and keep the vendor SDK unchanged. Leave changes uncommitted.

For a whole app, identify the product and build entry. The [app checkpoint](skills/make-it-swift/recovery.md#whole-app-checkpoints) tracks each team target, remaining legacy code, external wrappers and coverage gaps.

> Read and follow `<skill-directory>/make-it-swift/SKILL.md`. Migrate the entire LoginSample app defined by project.yml. Convert navigation, retire bridges and verify Swift 6 per target. Leave changes uncommitted.

For an interrupted session, open either checkout on the same machine and point the next host at the same skill.

> Read and follow `<skill-directory>/make-it-swift/SKILL.md`. Resume my previous migration. Leave changes uncommitted.

The skill directs the host to save local checkpoints and isolate staged, unstaged or untracked edits in a sibling worktree. Keep both checkouts and Git metadata. See [recovery instructions](skills/make-it-swift/recovery.md) for prerequisites, multiple migrations and stale checks. Automatic discovery and a live Codex to Claude Code handoff remain unverified.

Keep the bundled login sample unchanged for the separate migration trial.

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
