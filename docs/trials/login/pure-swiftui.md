# Full login sample migration

This follow-up covers the entire app. The [single-screen trial](README.md) separately verifies the original Objective-C delegate boundary. Both start from the same committed fixture at `a499a90`, exported as standalone commit `2c4fb7b8f931d15e7e27bec9e2c8d57e68f0f5a5`. The full migration used a separate worktree on `feat/5-pure-swiftui`.

## Changes

- LoginSampleApp launches HomeView in a WindowGroup. Home owns the displayed status and presents LoginView with `fullScreenCover`.
- LoginView owns the username and secure password fields. It returns success, failure or cancellation through a Swift closure. Home updates the label and closes the cover. LocalSignIn keeps the fixed comparison in plain Swift.
- The regenerated app target compiles four Swift files. The source tree, generator spec, plist and Xcode project contain no Objective-C source or headers, storyboard files or references, UIKit imports, view controllers or application delegates. The UI test source is unchanged.
- A clean export with the [full migration patch](pure-swiftui.patch) applied and XcodeGen 2.46.0 rerun matched the tested project and source files.

## Reproduction

Follow the first shell block in the [trial instructions](README.md) to create a clean standalone app. Use the exact fixture tree listed there because this patch has zero context. Apply only the full migration patch. The earlier count probe depends on the removed Objective-C caller.

```sh
git apply --unidiff-zero --check "$evidence/pure-swiftui.patch"
git apply --unidiff-zero "$evidence/pure-swiftui.patch"
xcodegen generate
git diff --exit-code HEAD -- UITests
xcodebuild -project LoginSample.xcodeproj -scheme LoginSample \
  -configuration Debug -destination 'platform=iOS Simulator,name=iPhone 17,OS=26.5' \
  -parallel-testing-enabled NO -derivedDataPath ../pure build test
```

## Results

The fresh Debug build and all three LoginRouteTests passed with zero failures on iPhone 17 Simulator, iOS 26.5, using the same host and toolchain as the first trial. Settings confirmed Swift 6.0 and iOS 16.0 deployment. Success returned **Signed in**, failure returned **Invalid credentials** and cancellation returned **Login cancelled**. Each test found **Open login** again.

Xcode skipped App Intents metadata and reported an unavailable debugger version. No Swift concurrency warnings appeared. The tests verify visible results. Closure invocation counts, repeated presentations in one launch, physical devices, iOS 16 runtime and Release were not tested.
