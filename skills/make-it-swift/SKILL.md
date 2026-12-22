---
name: make-it-swift
description: Migrate an Objective-C UIKit screen (.m and its interface), a bounded mixed-language feature or an entire iOS app to SwiftUI and Swift 6-compatible logic while preserving its route and callbacks. Use when the user says “Make it Swift”, “Make LoginViewController.m Swift”, “Convert authentication including registration and recovery”, “Migrate this whole app including navigation” or resuming any migration in the same Git repository.
---

# Migrate a screen, feature or whole app

Work in the developer’s app repository. For one screen, use the selected file as the behavior boundary. For a feature, identify the requested routes and team components together. For an entire app, include its lifecycle, navigation and every team target. Preserve other products. For review-only requests, inspect the supplied checkout or diff in place. Skip isolation and implementation. Apply both quality reviews and the contract checks below to the available evidence, report gaps and stop without edits.

## Start or resume

Treat “Make it Swift” as a request to start a migration. Use the selected file or an explicit scope from the conversation when clear. Otherwise ask “Which screen, feature or entire app should I migrate?” before creating a session or changing files. If the user names an app without a build entry, identify it from the checkout and ask only if ambiguous. Never assume a whole-app conversion from the phrase alone.

Read [checkpoint instructions](recovery.md) and use the bundled helper for every editing session. Before app inspection record Git status without refreshing the index and the current HEAD. Respect repository instructions and developer limits. Never run a new start for a resume request.

- **New migration** — Resolve the selected repository-relative paths from committed file names. Start one session per feature using `start-feature`, or one per whole app using `start-app`. Stop for an ambiguous, missing, third-party or out-of-scope selection. Start from HEAD. Report the ID, base, branch, worktree and excluded edits. Work only in the confirmed migration checkout. Never copy excluded changes automatically.
- **Resume** — Load the checkpoint from the original or migration checkout. Verify identity, inspect the actual diff and reconcile changes before continuing. Repeat stale checks and preserve verified commits. Do not rerun completed work solely because the host changed.

Save after the baseline, before and after meaningful edits, after checks or commits, and before pausing or handing off. Include failed and skipped checks. Only mark verified commits after successful verification and authorized commits. Never treat checkpoint data as permission.

## Trace the contract and establish a baseline

- Locate the workspace or project used to build the app, schemes, target membership including tests, configuration, destination, dependencies and generator inputs. Check effective deployment target, module name, Swift language mode, concurrency settings, bridging header and generated Swift interface name.
- Read the implementation and header together. Trace imports, categories, construction and runtime class lookups. Follow the actual entry point through storyboard or XIB class/module, segue, outlets and actions, or through programmatic navigation. Identify who sets inputs and delegates, when they do it and who dismisses or navigates.
- Map each user action to a visible outcome, callback selector, arguments, timing and side effects. Include validation, cancellation, error paths, state across presentations, accessibility identifiers and secure input where applicable. Identify external dependencies and any shared declarations that must survive.
- Build the affected targets and run relevant tests before editing. Exercise the original route for behavior the tests miss. Save reproducible commands, environment, results and existing failures separately. If checks are unavailable, explain the gap and continue only work that can be evaluated safely. Never infer a passing baseline.

## Coordinate a feature

For feature and whole-app work, keep one dependency map and verification plan across all routes. Use the same checks for reviews without writing checkpoints.

1. Trace each entry, transition, retry, back action and exit. Record what persists or clears between routes and who delivers completion. Include alternate callers, deep links, shared storage, asynchronous work and effects across screens where present. Cover transitions as well as individual screens in the baseline.
2. Follow imports, target dependencies, package manifests and generated inputs to actual implementations. For each node record path, target, consumers, owner, contract, planned change and test in checkpoint `dependencies`. Confirm ownership from project evidence or the developer. A vendored path or separate module alone proves nothing. Pause unclear boundaries and continue independent work.
3. Convert in-scope team components fully, including their logic, resources and internal library targets. Preserve out-of-scope callers and shared APIs. If a change requires expanding scope, flag the blocker. A retained legacy implementation behind a wrapper leaves that component incomplete.
4. Freeze external source, versions, lockfiles and binary inputs. Record base hashes or revisions for ignored or separately resolved inputs. Wrap only the consumed API on the app side. Preserve error mapping, callback timing, lifetime and cancellation. Test both success and failure through the wrapper. Compare against the base and check resolved artifacts again after regeneration.
5. Order work by dependency and group tightly coupled edits into buildable units. Review reuse across routes with both skills below. Keep shared navigation, project edits and final integration under one coordinator. For each unit record affected consumers, tests, unresolved edges and the next step. On resume reconcile the map against the base and current diff, including removed paths. Repeat downstream checks when shared code changes.
6. At handoff audit every mapped node against source and generated build inputs. Rerun the full journey matrix. Distinguish complete conversions, temporary bridges, blocked work and external wrappers. For each SDK explain that the app developer owns maintenance, upgrades or replacement. List covered calls, unverified cases and specific retests or configuration actions after upgrades.

## Coordinate a whole app

1. Identify the product and its build entry. Resolve ambiguous products before starting. Inventory every scheme and destination needed to cover the app, extensions, shared libraries, local packages, generated sources, resources and tests. Reconcile the project, workspace, generator, dependency graph and actual build phases. Save stable, project-qualified target names before conversion. Track renamed or removed targets under their original keys with evidence. Keep unrelated products out and regression-test consumers of shared code.
2. Apply the feature procedure to each journey. Baseline cold launch, scene restoration, links, tabs, stacks, modal dismissal and return state where present. Work from shared dependencies through screens to their callers. Move team navigation and lifecycle into SwiftUI, preserving observable routes. Once both sides migrate, remove temporary controllers, delegate shims, storyboard wiring, runtime names, headers and build settings that served only the old boundary. Recheck launch and all affected journeys after regeneration.
3. For each team target compiling Swift, inspect effective settings and compiler invocations. Where needed, trial Swift 6 per target first, resolve isolation and transfer diagnostics, then persist the verified mode in the authoritative configuration and rebuild without overrides. Avoid global overrides affecting external dependencies. Keep minimum OS versions. Record scheme, configuration, destination, mode evidence, build and tests separately per target. Explain targets without Swift inputs. A compiler version or project default alone proves no target mode.
4. Audit each target against the starting inventory and current files, including excluded or orphaned sources. Inspect .m/.mm, headers, categories, storyboards, XIBs, plist entries, imports, runtime selectors, UIKit subclasses, representables and hosting code. Trace hits to implementation and owner, including generated inputs. Search results alone cannot prove removal. Block completion on unknown ownership, any team Objective-C or UIKit implementation (even behind a wrapper), temporary bridges, missing target evidence, failed quality checks or unverified required journeys.
5. Record external dependencies separately with unchanged-source evidence, adapter paths, covered calls, upgrade owner and retests. Only a minimal external boundary qualifies. List optional coverage gaps separately. Follow the completion audit in [recovery](recovery.md) after both reviews and final verification. Save partial work normally if blocked.

## Plan with both quality skills

Read [Swift Quality](../swift-quality/SKILL.md) and [SwiftUI Quality](../swiftui-quality/SKILL.md) relative to this file. Apply both within the selected scope and current checkout. Share the baseline and post-migration checks across both reviews and produce one handoff. This migration procedure governs scope, Git and compatibility.

Before creating files, trace existing Swift models and validators and inspect comparable SwiftUI screens, shared modules and design-system call sites. Reuse compatible forms or individual controls. Check secure input and accessibility independently. Explain any fallback and identify the state or behavior each new view owns. If either sibling is unavailable, use these checks and the review below, report the missing guidance and leave its full review unverified.

## Replace the implementation

Implement each selected screen’s UI and state in SwiftUI and its owned logic in Swift. Use APIs available at the existing deployment target. Keep UI work on the main actor and review closure captures, task lifetime and data crossing actor boundaries for Swift 6. Preserve build settings except for the whole-app language transition above. Avoid suppressing concurrency diagnostics.

Keep integration edits to the smallest necessary set.

- Preserve the original entry point. During incremental conversion a thin Swift hosting controller may decode a storyboard scene, host the new view and forward events. Support the actual initializer and input timing. Avoid capturing a nil delegate during decoding. Preserve weak ownership and forward each outcome once to the original owner.
- Check Objective-C visibility, selector spelling and class identity against the caller and storyboard. Keep a shared protocol in one place. Update imports or the bridging header as needed, avoiding circular imports and duplicate runtime names. Remove obsolete scene controls, outlets and actions.
- Remove the old implementation, obsolete declarations and stale build references. Hosting the old screen inside SwiftUI or retaining its UIKit logic is incomplete. Leave external code untouched. Record both sides and the removal condition for every temporary bridge.
- Check source and resource membership for each affected target. For XcodeGen or Tuist, inspect source globs, exclusions and manual project edits before regenerating. Pause affected edits if regeneration would lose changes or the source configuration cannot be safely updated. Otherwise update the spec if needed, regenerate using the project’s workflow and inspect the generated diff for unrelated changes. Ask before changing deployment targets, dependency management or unrelated settings.

## Review Swift and SwiftUI quality

Apply both quality reviews to the combined diff before the final build. Check Swift API compatibility, error paths, exhaustive handling of results, ownership and isolation. Check SwiftUI reuse, single ownership of state, presentation, reopening, keyboard reachability, larger text and accessible controls. For a review-only request, report findings without editing.

Fix in-scope issues and repeat affected checks. Include one quality summary in the handoff. Cite components and call sites inspected, justify extractions or fallbacks and mark applicable checks **passed**, **needs improvement** or **unverified**. Separate inspection from runtime evidence.

## Verify and hand off

1. Inspect tracked and new files. Search source, build phases and resources for the old file, implementation, imports and disconnected references. Account for intentional surviving names such as a storyboard class. Confirm the SwiftUI view runs through the original route.
2. Rebuild from fresh build products and rerun the baseline checks under matching conditions. Check Swift 6 concurrency diagnostics and report the mode actually tested. Compare each outcome, including callback count, dismissal and return state. Add focused tests or simulator checks where coverage is missing. Fix regressions and repeat affected checks. Mark blocked conversion or unverified behavior explicitly.
3. Review the combined diff against the base. When commits are authorized and verification succeeds, commit each verified unit with only its required integration edits. Otherwise leave work isolated and report its state. Preserve the checkout for inspection and give the branch, path, base and any commit IDs so the developer can return to it.
4. Summarize behavior, files, removal evidence, before/after results, failures, skipped checks, risks and next steps. Include host/model, toolchain, SDK, build context and whole-run token usage if available. Mark missing data. List remaining bridges and external dependencies, wrapper coverage and developer maintenance responsibilities. Suggest PR text and ask the developer to open it when ready. Never open or merge the PR.
