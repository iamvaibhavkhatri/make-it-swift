---
name: swiftui-quality
description: Build, review or refactor SwiftUI views in an existing app, including mixed UIKit projects. Use for component reuse, form decomposition, state ownership, presentation, accessibility and layout. Also supports the UI portion of a migration.
---

# SwiftUI quality

Keep reviews read-only. For edits, inspect project guidance, working changes, target settings and the requested UI contract first. Preserve unrelated work. During migration use the existing isolated checkout, baseline and scope. Leave project settings and shared APIs alone unless explicitly in scope.

## Discover before creating

Trace a comparable screen from its call sites to the definitions it uses. Search the app, linked packages and shared modules for complete forms, individual controls, styles, modifiers, validation and design tokens. Check target visibility, availability and actual configuration. A matching name or screenshot alone is insufficient.

1. Reuse an existing form when it preserves the contract. Avoid a wrapper that only forwards the same arguments.
2. Otherwise compose compatible fields and buttons. Check raw versus formatted bindings, validation timing, secure entry, focus, keyboard behavior, submit actions, disabled states, localization and accessibility. Reuse can differ by field.
3. If a control falls short, check its supported configurations and sibling implementations. For example, reuse a compatible account field but reject a visually masked plain text field for a password. If no compatible secure variant exists, use a native secure field with existing styling. Explain the gap. Never weaken the contract or change other screens to force reuse.

## Decide where to split

- Give each value one owner. Keep transient input private to the smallest view that needs it. Pass values for display, bindings for shared edits and actions for events. Follow the app’s observation model and deployment target. Avoid duplicate state derived from an input.
- A form that owns input and emits submit and cancel can be a dedicated view in its own file. Keep validation rules outside rendering and keep presentation with its existing owner. Leave simple layout inline where extraction would only rename a stack. Follow local folders and naming. No fixed file count or mandatory view model.
- Check view identity across refresh, dismissal and reopening. Avoid work with side effects in body. Tie asynchronous work to the intended lifetime and prevent stale updates after dismissal.
- Preserve semantic controls, accessible labels, identifiers, reading order and secure input. Check flexible sizing, safe areas, long translations, Dynamic Type and keyboard reachability before adding fixed frames or scrolling.

## Verify

For edits, build the affected target and exercise the original entry point, actions, dismissal and reopening. For a new view without an entry point, use a preview or test host and mark app integration unverified. Check small layouts, larger text and assistive technology where available. Fix regressions and rerun affected checks. Share migration builds and tests when part of a migration.

Report the definitions and call sites checked, reuse decisions, any fallback and the responsibility of each new view. Cite file locations for problems. Mark checks passed, needs improvement or unverified with evidence. Distinguish runtime verification from inspection. Do not commit or publish without authorization.
