---
name: swift-quality
description: Write, review or refactor Swift logic in an existing project. Use for API design, domain types, error handling, ownership, Swift 6 concurrency or interoperability with Objective-C. Also supports the logic portion of a migration.
---

# Swift quality

Respect the requested scope. For a review, inspect and report without edits. For implementation, check repository guidance and working changes first. Preserve unrelated edits. When invoked during migration, stay in the migration checkout and use its baseline, edit limits and verification plan.

## Establish the contract

Read the selected code, callers, tests and comparable project APIs. Check the target’s Swift language mode, concurrency settings, deployment target and module boundaries. Trace inputs, outputs, side effects, failure paths and timing. Look for existing domain models, validators and services before introducing types or logic.

## Design and review

- **API and types** — Read proposed names at the call site. Preserve argument labels and external contracts. Prefer immutable values and the narrowest access that works across targets. Use reference identity only where needed. Keep a screen-specific type local until another consumer needs it.
- **Behavior** — Represent mutually exclusive states explicitly. Reuse a matching action or result type. If cancellation is distinct from failure, preserve both through every switch and callback. Never silently trim, normalize or coerce inputs. For example, converting a PIN to an integer loses leading zeros.
- **Failure paths** — Distinguish absence, invalid input and operational failures. Avoid force unwraps, swallowed errors and invented defaults that change behavior. Preserve actionable errors without logging secrets.
- **Ownership and concurrency** — Trace who retains delegates, closures, observers and tasks. Check for cycles and for weak captures that can drop required work. Keep UI mutations on the main actor. For asynchronous work, identify cancellation, stale results after suspension and values crossing isolation boundaries. Resolve diagnostics without lowering checks or adding unchecked conformances as a shortcut.
- **Mixed targets** — Inspect the generated interface when Objective-C callers remain. Verify class identity, selectors, nullability, callback arguments, lifetime and delivery thread. Keep interop details at the boundary and avoid duplicate protocol declarations.

## Verify

Compare the diff with the contract. For requested edits, build the affected targets in their existing mode and run focused tests for normal, boundary, failure and cancellation paths as applicable. Fix in-scope regressions and repeat affected checks. During migration share the parent workflow’s build and tests.

Report concrete findings by impact with file locations, observable consequences and the smallest justified correction. Mark checks passed, needs improvement or unverified. Separate inspection from execution and identify skipped checks. Do not commit or publish without authorization.
