# Roadmap to v1.0.0

Milestone 1 is in progress with the [pre-migration sample](../Samples/LoginSample/README.md). The remaining milestones are pending. The [architecture](ARCHITECTURE.md) defines the intended scope.

## 1. Prove one screen

Build a mixed-language sample before and after migrating `LoginViewController.m`. Open login from its original storyboard route. Check success, failure and cancellation through the existing Objective-C callback path. Confirm the old implementation is gone.

## 2. Prove isolation and recovery

Start with staged, unstaged and untracked edits. Interrupt the migration and resume in the other host. Compare the original files and index with their starting state. Verify migration commits exclude local changes, earlier verified commits survive and stale checks rerun.

## 3. Migrate a feature

Include a team-owned component and an external SDK. Confirm the component is fully converted, the SDK is unchanged and its wrapper works. Check that the handoff identifies the developer’s ongoing responsibilities and any specific follow-up actions.

## 4. Migrate a whole app

Convert surrounding navigation, remove the temporary login bridge and retest the route. Verify each target in Swift 6 mode. Audit remaining UIKit and Objective-C by ownership. Any outstanding team-written legacy implementation blocks completion. Report external wrappers and unverified behavior separately.

## 5. Verify release readiness

Test clean installation and representative migrations in Claude Code and Codex across the planned configurations. Regenerate Tuist and XcodeGen samples to confirm changes persist. Document tested versions, gaps, setup, recovery and [reproducible benchmark results](DEVELOPMENT.md#evidence-for-future-implementation). Review the license and contributor guidance.

## Release decision

The first public release is planned as stable `v1.0.0`, with no public previews or prereleases. Verify file, feature and whole-app migrations first. Present evidence, limitations and proposed release notes to the owner. Keep the repository private and wait for separate explicit authorization before tagging or publishing. See [release policy](../CONTRIBUTING.md#releases-and-fixes).
