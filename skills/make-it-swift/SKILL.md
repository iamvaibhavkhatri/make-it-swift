---
name: make-it-swift
description: Migrate one selected Objective-C UIKit screen (.m and its interface) in an iOS app to SwiftUI and Swift 6-compatible logic while preserving its route and callbacks. Use for requests like “Make LoginViewController.m Swift.” Excludes feature and whole-app conversions.
---

# Migrate one screen

Work in the developer’s app repository. Treat the file as the scope of behavior to replace. Multiple new Swift files are fine. Keep neighboring implementations intact. For review-only requests, inspect the supplied checkout or diff in place. Skip isolation and implementation. Apply both quality reviews and the contract checks below to the available evidence, report gaps and stop without edits.

## Isolate the work

1. Before inspecting app code, run `git status --short --branch --untracked-files=all` and record `git rev-parse HEAD`. Respect repository instructions and the developer’s limits on edits and commits.
2. Create a fresh migration branch from that commit. For a clean tree use `git switch -c <branch> <base>`. For **any** staged, unstaged or untracked changes use `git worktree add -b <branch> <new-directory> <base>` instead. Choose an unused directory outside the original checkout. Leave its files and index alone. Run every subsequent operation in the migration checkout. Confirm the branch, path and base, and tell the developer which local changes were excluded.
3. Resolve the selection there. If missing at the base, ambiguous, third-party or outside the one-screen scope, explain the conflict and obtain a valid selection before editing. Never copy local edits into the migration automatically.

## Trace the contract and establish a baseline

- Locate the workspace or project used to build the app, schemes, target membership including tests, configuration, destination, dependencies and generator inputs. Check effective deployment target, module name, Swift language mode, concurrency settings, bridging header and generated Swift interface name.
- Read the implementation and header together. Trace imports, categories, construction and runtime class lookups. Follow the actual entry point through storyboard or XIB class/module, segue, outlets and actions, or through programmatic navigation. Identify who sets inputs and delegates, when they do it and who dismisses or navigates.
- Map each user action to a visible outcome, callback selector, arguments, timing and side effects. Include validation, cancellation, error paths, state across presentations, accessibility identifiers and secure input where applicable. Identify external dependencies and any shared declarations that must survive.
- Build the affected targets and run relevant tests before editing. Exercise the original route for behavior the tests miss. Save reproducible commands, environment, results and existing failures separately. If checks are unavailable, explain the gap and continue only work that can be evaluated safely. Never infer a passing baseline.

## Plan with both quality skills

Read [Swift Quality](../swift-quality/SKILL.md) and [SwiftUI Quality](../swiftui-quality/SKILL.md) relative to this file. Apply both within the selected screen and current checkout. Share the baseline and post-migration checks across both reviews and produce one handoff. This migration procedure governs scope, Git and compatibility.

Before creating files, trace existing Swift models and validators and inspect comparable SwiftUI screens, shared modules and design-system call sites. Reuse compatible forms or individual controls. Check secure input and accessibility independently. Explain any fallback and identify the state or behavior each new view owns. If either sibling is unavailable, use these checks and the review below, report the missing guidance and leave its full review unverified.

## Replace the implementation

Implement the screen’s UI and state in SwiftUI and its owned logic in Swift. Use APIs available at the existing deployment target. Keep UI work on the main actor and review closure captures, task lifetime and data crossing actor boundaries for Swift 6. Preserve language mode and other build settings. Avoid suppressing concurrency diagnostics.

Keep integration edits to the smallest necessary set.

- Preserve the original entry point. A thin Swift hosting controller may decode a storyboard scene, host the new view and forward events. Support the actual initializer and input timing. Avoid capturing a nil delegate during decoding. Preserve weak ownership and forward each outcome once to the original owner.
- Check Objective-C visibility, selector spelling and class identity against the caller and storyboard. Keep a shared protocol in one place. Update imports or the bridging header as needed, avoiding circular imports and duplicate runtime names. Remove obsolete scene controls, outlets and actions.
- Remove the old implementation, obsolete declarations and stale build references. Hosting the old screen inside SwiftUI or retaining its UIKit logic is incomplete. Leave external code untouched. Record both sides and the removal condition for every temporary bridge.
- Check source and resource membership for each affected target. For XcodeGen or Tuist, inspect source globs, exclusions and manual project edits before regenerating. Pause affected edits if regeneration would lose changes or the source configuration cannot be safely updated. Otherwise update the spec if needed, regenerate using the project’s workflow and inspect the generated diff for unrelated changes. Ask before changing deployment targets, dependency management or unrelated settings.

## Review Swift and SwiftUI quality

Apply both quality reviews to the combined diff before the final build. Check Swift API compatibility, error paths, exhaustive handling of results, ownership and isolation. Check SwiftUI reuse, single ownership of state, presentation, reopening, keyboard reachability, larger text and accessible controls. For a review-only request, report findings without editing.

Fix in-scope issues and repeat affected checks. Include one quality summary in the handoff. Cite components and call sites inspected, justify extractions or fallbacks and mark applicable checks **passed**, **needs improvement** or **unverified**. Separate inspection from runtime evidence.

## Verify and hand off

1. Inspect tracked and new files. Search source, build phases and resources for the old file, implementation, imports and disconnected references. Account for intentional surviving names such as a storyboard class. Confirm the SwiftUI view runs through the original route.
2. Rebuild from fresh build products and rerun the baseline checks under matching conditions. Check Swift 6 concurrency diagnostics and report the mode actually tested. Compare each outcome, including callback count, dismissal and return state. Add focused tests or simulator checks where coverage is missing. Fix regressions and repeat affected checks. Mark blocked conversion or unverified behavior explicitly.
3. Review the combined diff against the base. When commits are authorized and verification succeeds, commit only the replacement and required integration edits together. Otherwise leave work isolated and report its state. Preserve the checkout for inspection and give the branch, path, base and any commit IDs so the developer can return to it.
4. Summarize behavior, files, removal evidence, before/after results, failures, skipped checks, risks and next steps. Include host/model, toolchain, SDK, build context and whole-run token usage if available. Mark missing data. List remaining bridges and external dependencies, wrapper coverage and developer maintenance responsibilities. Suggest PR text and ask the developer to open it when ready. Never open or merge the PR.
