# Make It Swift

Make It Swift is a project for developers moving iOS apps from Objective-C and UIKit to Swift 6 and SwiftUI with Claude Code or Codex.

**Status** — Milestone 1 has started with a [mixed-language login sample](Samples/LoginSample/README.md). The [single-screen skill](skills/make-it-swift/SKILL.md) is ready for a migration trial. There is no published release.

## Try one screen in an app checkout

Start Claude Code or Codex in the iOS app repository. Give the host read access to the [skill file](skills/make-it-swift/SKILL.md) and permission to work in the app and create a sibling worktree. Use Git, the app’s dependencies and project generator if applicable, Xcode with Swift 6 support and a simulator suitable for the app’s tests.

Point the host directly at the file, substituting its accessible path and the screen you want to replace.

> Read and follow `<skill-directory>/make-it-swift/SKILL.md`. Make `LoginViewController.m` Swift. Preserve the original route and callbacks. Leave changes uncommitted for review.

The skill is a shared instruction file. Automatic discovery and execution in each host are unverified. The host needs shell and file access to run checks and make edits. If the app has local edits, the skill directs the host to work from committed HEAD in a separate worktree. Return to the reported checkout and inspect Git status and the diff before continuing interrupted work. Automatic recovery is planned.

Keep the bundled login sample unchanged for the separate migration trial.

## Planned broader workflow

Choose a file, a feature or a whole app. The goal is to finish in one session when practical and resume from a local checkpoint in either host when interrupted.

For example, selecting `LoginViewController.m` should replace the login screen and its logic while keeping the original storyboard route and Objective-C callbacks working. The tool may need to update callers or project references. It should leave unrelated screens alone.

The planned workflow will isolate changes on a migration branch, compare checks against a baseline and commit verified changes together with their integration edits. The developer will receive a summary of checks, remaining work, third-party dependencies and token use, plus a suggested pull request description. The developer opens the PR.

## Explore the project

- [Architecture](docs/ARCHITECTURE.md) describes the planned workflow, compatibility and migration boundaries.
- [Roadmap](docs/ROADMAP.md) defines the evidence needed for the first stable release.
- [Development](docs/DEVELOPMENT.md) explains what contributors can check today.
- [Contributing](CONTRIBUTING.md) covers branches, review and releases for this repository.
- [Security](SECURITY.md) explains how to report sensitive issues privately.
- [Changelog](CHANGELOG.md) tracks actual changes.

## License

[MIT](LICENSE)
