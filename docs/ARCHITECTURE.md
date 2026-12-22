# Planned migration architecture

This design describes future work in a developer’s iOS repository. The [single-screen skill](../skills/make-it-swift/SKILL.md) provides initial instructions for one Objective-C UIKit screen. The [login trial](trials/login/README.md) verified one screen. The [checkpoint helper](../skills/make-it-swift/recovery.md) supports local recovery. Cross-host validation remains pending. [Contributing](../CONTRIBUTING.md) governs development of the tool itself.

## One workflow across hosts

Thin Claude Code and Codex adapters will handle discovery and host capabilities. One shared skill will coordinate the migration. Portable instructions may help other hosts, which will be labeled untested until verified.

The coordinator will own scope, checkpoints, shared project edits, integration, verification and commits. When the host supports delegation and the benefit justifies the token cost, specialists can take independent or complex tasks with distinct file ownership. Otherwise the coordinator will perform the same steps directly.

Lightweight shell and Swift scripts will inspect settings, map likely dependencies, run builds, summarize errors and save state locally. The agent will use relevant excerpts to reason about behavior and fixes. It will load only the needed guides for interoperability, Swift 6, UIKit, storyboards, XIBs, SwiftUI and verification.

Check the installed SDK and local Xcode documentation first, then official Apple or Swift documentation as needed. Xcode MCP is optional. Share concise findings and reuse them when SDK and deployment target match. Reuse unchanged project analysis across steps.

## Intended v1 coverage

| Area | Planned coverage |
| --- | --- |
| Build environment | Xcode with Swift 6 support, projects and workspaces, multiple targets, schemes and configurations |
| Dependencies | Swift Package Manager, CocoaPods, Carthage, internal frameworks, libraries and local packages |
| App structure | Objective-C, Swift and mixed apps using MVC, MVVM, VIPER, coordinators or custom architectures |
| UI | Storyboards, XIBs, programmatic UIKit and existing SwiftUI |

Preserve deployment targets, dependency managers and unrelated build settings. Explain the impact and ask before changing them for compatibility. For Tuist and XcodeGen, locate the source configuration and make changes that survive regeneration. Pause the affected work if that source cannot be updated safely.

## From selection to handoff

### 1. Isolate the migration

Check Git status before inspecting the selected file, feature or app. Create a dedicated migration branch. If any staged, unstaged or untracked changes exist, automatically use a separate worktree on that branch from the current HEAD commit. Leave the original files and index untouched. Report the base commit, worktree and exclusion of uncommitted changes. Flag requested files missing from that commit.

### 2. Establish a baseline

In the selected worktree, identify targets, callers, routes and dependencies. Build and run relevant existing tests. Record pre-existing failures separately so later checks can identify regressions.

### 3. Convert by ownership and scope

| Code | Required outcome |
| --- | --- |
| Team-owned code in scope, including internal libraries | Replace Objective-C logic with Swift and UIKit implementations with SwiftUI. A wrapper cannot complete this work. Mark blocked conversions incomplete. |
| Team-owned code outside scope | Preserve implementations and unrelated behavior. Limit supporting edits to necessary headers, connections, project references and callers. Record both sides and the reason for any minimal temporary bridge. Remove it once both sides migrate. |
| Third-party code | Leave it unchanged. Wrap only as needed in Swift or SwiftUI and verify integration. |

For file and feature migrations, write Swift 6-compatible code while preserving the target’s language settings. For a full target, resolve concurrency issues and verify a build in Swift 6 mode before making that mode permanent. Always report whether that mode was tested.

For example, inspect `LoginViewController.m`, its header, storyboard scene, target and Objective-C caller. Replace the screen and logic. A hosting controller may present the new view and forward callbacks while the old route remains outside scope. Check that the original implementation is gone and that success, failure and cancellation still reach the expected destinations.

Resolve routine issues autonomously. Preserve behavior when intent is unclear and document outstanding work in the app repository. For consequential decisions or required user actions, explain the impact and specific action needed. Pause only affected work and continue independent tasks.

### 4. Verify and checkpoint

Review the combined diff and behavior, build, check Swift 6 concurrency and run relevant tests. Fix migration errors and repeat affected checks. Add focused tests, simulator comparisons or accessibility checks where risk warrants them.

Commit each working unit with required integration edits after verification. Exclude unrelated changes. Isolate failed work and preserve earlier verified commits. Automatically save a local checkpoint outside committed history, readable by both hosts. Record scope, base commit, branch, worktree, targets, dependencies, changed files, checks and evidence, commit IDs, open work and remaining bridges. On resume, compare current state with the checkpoint and rerun checks affected by changes.

### 5. Hand off to the developer

Summarize commits, behavior, incomplete work, bridges and checks that passed, failed or could not run. Name each external dependency, describe wrapper coverage and remaining actions, and tell the developer they own maintenance, upgrades or replacement.

Report host-measured token use for the whole run. Break out specialists, retries and cached tokens where available without counting included usage twice. Label estimates and missing data.

Provide a suggested PR description and always ask the developer to open the PR. The migration agent must never open or merge it.
