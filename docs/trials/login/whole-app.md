# Whole-app trial · Issue #13

This trial starts **after** the [screen migration](README.md). Home still uses Objective-C to present the storyboard login controller, which hosts a SwiftUI form and forwards three outcomes to a weak delegate. The whole-app task includes both ends of that bridge.

## Reproduce the starting state

From the tool root export a copy. Run the migration only in the standalone app. The local fixture commit below provides a stable base for isolation.

```sh
helper="$PWD/skills/make-it-swift/scripts/checkpoint.py"
evidence="$PWD/docs/trials/login"
trial=$(mktemp -d)
mkdir "$trial/app"
git archive a499a90:Samples/LoginSample | tar -xf - -C "$trial/app"
cd "$trial/app"
git init -b main
git apply --unidiff-zero "$evidence/migration.patch"
xcodegen generate
git add .
git -c user.name=Fixture -c user.email=test@example.invalid commit -m 'test: import bridged screen'
git rev-parse HEAD 'HEAD^{tree}'
```

The trial used root commit `7fbb0dcc5d6d86738bab19f4d1e1d94889438ba2`. Compare tree `c4be63c1bc139e1e180354721f222b5788588510` because commit metadata varies.

1. Stage an edit to README.md, append a second edit without staging and add untracked notes. Record checksums of both files and the Git index. Follow [local recovery](../../../skills/make-it-swift/recovery.md) and run `python3 "$helper" start-app project.yml`. Switch to the reported sibling worktree. Confirm it contains only the committed baseline.
2. Build and run the original tests. Save both targets and record the remaining team code. Try saving that audit with `--complete`. The helper rejected the LoginSample legacy entries and accepted a partial save.
3. Replace the app entry and Home, extract the existing LoginView, strip Objective-C exposure from LocalSignIn and drop the old controllers, storyboard and scene routing. Update project.yml and regenerate with `xcodegen generate`. Check the generated phases and plist. Use a fresh derived data directory for each run.

```sh
xcodebuild -project LoginSample.xcodeproj -scheme LoginSample -configuration Debug \
  -destination 'platform=iOS Simulator,name=iPhone 17 Pro,OS=26.5' \
  -parallel-testing-enabled NO -derivedDataPath "$trial/$phase" build test
```

Set `phase` to `baseline` or `converted` before each command. The trial used the booted device ID. Inspect each module’s Swift driver invocation for `-swift-version 6` and iOS 16 deployment. Compare UITests against HEAD and check for new files.

The conversion reused HomeView, LoginSampleApp, the generator edit and README from the [earlier full patch](pure-swiftui.md). To compare independently, apply that full patch to another pristine export as documented there. The regenerated reference matched the converted files, excluding Git and local Xcode workspace and user data. The full patch expects the original fixture, so do not apply it on top of the screen patch.

## Target audit

Codex with GPT-6 ran on macOS 26.6.2 with Xcode 26.6 (17F113), Swift 6.3.3, XcodeGen 2.46.0 and iOS Simulator SDK 26.5.

| Team target | Source and build review | Debug mode |
| --- | --- | --- |
| LoginSample | LoginSampleApp, HomeView, LoginView and LocalSignIn in Sources. No remaining Objective-C, UIKit implementation, hosting bridge, scene delegate or storyboard wiring. | Swift 6 |
| LoginSampleUITests | Unchanged LoginRouteTests.swift in Sources. No legacy implementation. | Swift 6 |

Swift review covered exact credential comparison and exhaustive handling of success, failure and cancellation. SwiftUI review traced WindowGroup to HomeView. Home owns status and full-screen presentation. LoginView keeps local input, the original secure field and accessibility identifiers. Each terminal action calls one closure and Home dismisses the cover.

## Results

Both fresh Debug builds passed. All three unchanged tests passed before and after conversion. Each launched at **Signed out**, opened login and returned to **Open login**. The caller displayed **Signed in** for `demo` / `1234`, **Invalid credentials** for `demo` / `1235` and **Login cancelled** for empty-field cancellation. Xcode skipped App Intents metadata and reported an unavailable debugger version. No Swift concurrency warnings appeared.

Regeneration left the checkpoint current. After saving with `--complete`, a separate process resumed generation six from the original checkout without drift. The original README, notes and index checksums matched. Migration edits stayed uncommitted.

**External wrappers** — None in this app. The [Auth0.swift trial](../auth/auth0/README.md) is separate feature evidence.

**Coverage gaps** — The tests exercise one presentation per launch. Exact closure counts, repeated presentations, larger text, VoiceOver, physical devices, the minimum OS runtime, Release and upgrading a Swift 5 target remain unverified. Whole-run token usage was unavailable.
