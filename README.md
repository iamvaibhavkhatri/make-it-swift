# Make It Swift

Make It Swift is a planned migration tool for developers moving iOS apps from Objective-C and UIKit to Swift 6 and SwiftUI with Claude Code or Codex.

**Status** — Milestone 1 has started with a [mixed-language login sample](Samples/LoginSample/README.md). The migration skill is still planned. There is no published release.

## What a migration should look like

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
