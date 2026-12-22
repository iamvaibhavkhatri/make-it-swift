# Roadmap to v1.0.0

Milestones 1 through 4 are complete for the local workflow. Live handoff between Codex and Claude Code is deferred by the owner. The [architecture](ARCHITECTURE.md) defines the intended scope.

## 1. Prove one screen

The [login trial](trials/login/README.md) verified the original storyboard route, all three callbacks and removal of the old implementation. The [full SwiftUI follow-up](trials/login/pure-swiftui.md) covered this fixture only.

## 2. Prove isolation and recovery

The [local checkpoint workflow](../skills/make-it-swift/recovery.md) supports screen, feature and whole-app scopes in a shared Git repository.

- [x] Preserve staged, unstaged and untracked changes and exclude them from a trial commit.
- [x] Recover verified progress from another process and detect stale state.
- [x] Repeat an affected check after drift and verify that the original checkout remains intact. See [local verification](DEVELOPMENT.md#test-isolation-and-recovery).

## 3. Migrate a feature

The [authentication trial](trials/auth/README.md) verified the team component conversion, unchanged simulated SDK, both wrapper outcomes and maintenance guidance. The [Auth0 follow-up](trials/auth/auth0/README.md) verified the real SDK with local HTTP responses. All four UI tests passed before and after conversion. No live tenant or email delivery was tested.

## 4. Migrate a whole app

The [whole-app trial](trials/login/whole-app.md) converted Home and launch navigation, removed the temporary login bridge and passed all three original routes before and after conversion. The app and UI tests compiled in Swift 6 mode. The ownership audit found no remaining team UIKit or Objective-C implementation. Any outstanding team-written legacy implementation blocks completion. Report external wrappers and unverified behavior separately.

## 5. Verify release readiness

Track local evidence and open checks in the [release record](RELEASE.md).

- [x] Verify clean user and project discovery on both CLIs.
- [ ] Complete independent host migrations and paired migration benchmarks.
- [x] Replay screen, feature and whole-app patches in standalone exports.
- [x] Check XcodeGen and Tuist regeneration, pinned SwiftPM packages and a local CocoaPods workspace.
- [x] Compare Codex static reviews with and without skills.
- [ ] Resolve remaining coverage gaps and review the release decision.
- [x] Prepare installation instructions, contributor guidance and proposed notes.
- [ ] Deferred by owner — [live handoff trial](DEVELOPMENT.md#live-handoff-deferred).

Test clean installation and representative migrations in Claude Code and Codex across the planned configurations. Regenerate Tuist and XcodeGen samples to confirm changes persist. Document tested versions, gaps, setup, recovery and [reproducible benchmark results](DEVELOPMENT.md#evidence-for-future-implementation). Review the license and contributor guidance.

## Release decision

The first public release is planned as stable `v1.0.0`, with no public previews or prereleases. Verify file, feature and whole-app migrations first. Present evidence, limitations and proposed release notes to the owner. Wait for separate explicit authorization before tagging or publishing a release. See [release policy](../CONTRIBUTING.md#releases-and-fixes).
