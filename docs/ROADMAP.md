# Roadmap to v1.0.0

Milestones 1 and 2 are complete for the local workflow. Milestone 3 is next. Live handoff between Codex and Claude Code is deferred to Milestone 5. The [architecture](ARCHITECTURE.md) defines the intended scope.

## 1. Prove one screen

The [login trial](trials/login/README.md) verified the original storyboard route, all three callbacks and removal of the old implementation. The [full SwiftUI follow-up](trials/login/pure-swiftui.md) covered this fixture only.

## 2. Prove isolation and recovery

The [local checkpoint workflow](../skills/make-it-swift/recovery.md) supports one screen in a shared Git repository.

- [x] Preserve staged, unstaged and untracked changes and exclude them from a trial commit.
- [x] Recover verified progress from another process and detect stale state.
- [x] Repeat an affected check after drift and verify that the original checkout remains intact. See [local verification](DEVELOPMENT.md#test-isolation-and-recovery).

## 3. Migrate a feature

Include a team-owned component and an external SDK. Confirm the component is fully converted, the SDK is unchanged and its wrapper works. Check that the handoff identifies the developer’s ongoing responsibilities and any specific follow-up actions.

## 4. Migrate a whole app

Convert surrounding navigation, remove the temporary login bridge and retest the route. Verify each target in Swift 6 mode. Audit remaining UIKit and Objective-C by ownership. Any outstanding team-written legacy implementation blocks completion. Report external wrappers and unverified behavior separately.

## 5. Verify release readiness

- [ ] Run the [live handoff trial](DEVELOPMENT.md#live-handoff-deferred-to-milestone-5). Interrupt a migration in Codex, resume in Claude Code and confirm the host repeats stale checks and preserves verified commits.

Test clean installation and representative migrations in Claude Code and Codex across the planned configurations. Regenerate Tuist and XcodeGen samples to confirm changes persist. Document tested versions, gaps, setup, recovery and [reproducible benchmark results](DEVELOPMENT.md#evidence-for-future-implementation). Review the license and contributor guidance.

## Release decision

The first public release is planned as stable `v1.0.0`, with no public previews or prereleases. Verify file, feature and whole-app migrations first. Present evidence, limitations and proposed release notes to the owner. Keep the repository private and wait for separate explicit authorization before tagging or publishing. See [release policy](../CONTRIBUTING.md#releases-and-fixes).
