# Swift and SwiftUI review of the login sample

Issue #6 applies the [screen review criteria](../../skills/make-it-swift/SKILL.md#review-swift-and-swiftui-quality) to the isolated pure SwiftUI result from issue #5. The skill still migrates one screen. The app-wide conversion was a separate request.

## What changed after inspection

The earlier version combined the title, two fields, credential state, validation call and actions in one fixed vertical stack. The controls worked in the three route tests. The stack had no way to scroll to an obscured action when the keyboard or larger text reduced available space.

| Area | Finding and decision |
| --- | --- |
| Reuse | Passed by inspection. The app target included only LoginSampleApp, HomeView, LoginView and LocalSignIn. HomeView used a native button. Neither the project spec nor the source tree supplied shared fields, a form or a design system. Keep TextField and SecureField with the original input settings and identifiers. Reuse LocalSignIn. |
| Composition | Improved. LoginForm now owns both private strings and emits submit or cancel. LoginView owns the heading, scrollable layout and mapping from credential validation to a result. HomeView owns presentation and status. Moving the form into its own file keeps credential edits local without introducing field wrappers or a view model. |
| Swift types | Passed by inspection. LoginView.Outcome is an app-defined enum. Success, failure and cancellation are mutually exclusive. Home handles every case and dismisses the cover. There is no second feature that needs a standalone result type. |
| Ownership | Passed by inspection. The views use value inputs and synchronous actions. No asynchronous task, shared credential store or delegate bridge remains. |
| Accessibility | Partially verified. The title has the header trait and the fields retain their identifiers. Large text, VoiceOver and constrained layouts still need runtime checks. |

## Mixed-project walkthrough

A separate planning exercise used a synthetic iOS 16 target. The proposed migration reused an existing account input and action enum, preserved raw strings and rejected a visually masked plain text field for the PIN. The available secure component required iOS 17, so the fallback was a native secure field with compatible styling. This was a design review only. A real mixed app still needs target access, behavior and integration checks.

## Verification

The earlier pure SwiftUI version passed all three UI tests. The reassessment started from that same source in an isolated worktree based on standalone commit `2c4fb7b8f931d15e7e27bec9e2c8d57e68f0f5a5`. XcodeGen 2.46.0 regenerated the project with five app sources. The original fixture and UI test source were unchanged.

Six direct Swift checks of LocalSignIn passed. Only the expected credential pair succeeded. The wrong password, changed username case, trailing username space, leading password zero and empty pair all failed as expected.

The initial simulator runner exited during startup. After an interruption cleared the temporary checkout, the fixture was exported again from `a499a90`. The new standalone baseline `d155cc5ed8f2296896ecc8e7d6543da0607ea154` has the same fixture tree as the original. The saved pure SwiftUI patch and form changes were reapplied in isolation.

The fresh Debug build and all three unchanged LoginRouteTests passed on iPhone 17 Simulator with iOS 26.5, Swift 6 and iOS 16 deployment. Success, invalid credentials and cancellation each returned to Home with the expected label. Repeated presentation within one launch, physical devices and Release remain unverified.

The [Swift](../../skills/swift-quality/SKILL.md) and [SwiftUI](../../skills/swiftui-quality/SKILL.md) reviews can also run independently. All three skill files passed structural validation. An independent planning exercise followed the sibling links and preserved caller-owned dismissal. Automatic discovery in both hosts remains unverified.
