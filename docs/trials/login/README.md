# Login screen trial · Issue #5

**Request** — “Make LoginViewController.m Swift.”

## Results

Both fresh Debug builds succeeded. All three unchanged LoginRouteTests passed before and after migration. Each test started at **Signed out**, tapped **Open login**, completed the action and found **Open login** again with the expected caller label.

| Input and action | Home selector | Caller label | Calls before | Calls after |
| --- | --- | --- | --- | --- |
| `demo` / `1234`, Sign in | `loginDidSucceed` | Signed in | 1 | 1 |
| `demo` / `1235`, Sign in | `loginDidFail` | Invalid credentials | 1 | 1 |
| Empty fields, Cancel | `loginDidCancel` | Login cancelled | 1 | 1 |

The skill asks for callback counts but leaves the method open. The original UI assertions cannot detect two identical callbacks. Both instrumented suites passed all three cases. The probe counted entries to `finishWithMessage:` by the time Home reappears. Each selector calls it synchronously once with a distinct string, so the label identifies the selector. This check covers one action per launch. It does not detect later events.

## Starting point

The [skill](../../../skills/make-it-swift/SKILL.md) and [fixture](../../../Samples/LoginSample/README.md) came from `a499a909bba056e8d5290969926f6a14ac979ba5`. The fixture tree `4fbcdde162c426d2bd9e796ee0689cbde3f15dbc` matches its introduction at `eed252f`. The standalone root commit was `2c4fb7b8f931d15e7e27bec9e2c8d57e68f0f5a5` on local `main`. Its tree matched the export. Repeating the commit can change its ID because of Git author and time metadata. The clean app branched to `feat/5-login-swift`. Only committed fixture files entered the trial.

Codex with GPT-6 ran on macOS 26.6.2 (25G83), x86_64, using Xcode 26.6 (17F113), Apple Swift 6.3.3, XcodeGen 2.46.0 and the iOS Simulator 26.5 SDK. The LoginSample scheme built LoginSample and LoginSampleUITests in Debug for an iPhone 17 simulator running iOS 26.5, with parallel testing disabled.

## Repeat in a new app repository

From the tool root with this evidence present, export the base. Run all app commands in the new directory. Keep the two patches outside the app.

```sh
evidence="$PWD/docs/trials/login"
trial=$(mktemp -d)
mkdir "$trial/app"
git archive a499a90:Samples/LoginSample | tar -xf - -C "$trial/app"
cd "$trial/app"
git init -b main
git add .
git commit -m 'test: import committed login fixture'
git status --short --branch --untracked-files=all
git rev-parse HEAD HEAD^{tree}
git switch -c feat/5-login-swift HEAD
xcodegen generate
git status --short
```

The first regeneration should leave a clean tree. Run the following in Bash or Zsh. Check that each test run succeeds before continuing. The separate [count probe](counts.patch) temporarily appends the number of calls to the caller’s result label. Each test launches a new app process and expects the original result followed by ` (1)`. Reverse the probe even if a test fails.

```sh
args=(-project LoginSample.xcodeproj -scheme LoginSample -configuration Debug
      -destination 'platform=iOS Simulator,name=iPhone 17,OS=26.5'
      -parallel-testing-enabled NO)
xcodebuild "${args[@]}" -derivedDataPath ../before -showBuildSettings
xcodebuild "${args[@]}" -derivedDataPath ../before build test
git apply "$evidence/counts.patch"
xcodebuild "${args[@]}" -derivedDataPath ../before test
git apply -R "$evidence/counts.patch"
git status --short
```

Apply the [migration diff](migration.patch) in the standalone app. The patch uses zero context to avoid whitespace from blank lines and tab-indented project context. Apply it only to the exact fixture tree above. It includes the generated project. Compare that project with a second regeneration, then build into a new directory.

```sh
git apply --unidiff-zero --check "$evidence/migration.patch"
git apply --unidiff-zero "$evidence/migration.patch"
cp LoginSample.xcodeproj/project.pbxproj ../expected.pbxproj
xcodegen generate
cmp ../expected.pbxproj LoginSample.xcodeproj/project.pbxproj
git status --short --untracked-files=all
git diff --check
xcodebuild "${args[@]}" -derivedDataPath ../after -showBuildSettings
xcodebuild "${args[@]}" -derivedDataPath ../after build test
git apply "$evidence/counts.patch"
xcodebuild "${args[@]}" -derivedDataPath ../after test
git apply -R "$evidence/counts.patch"
git apply --unidiff-zero --reverse --check "$evidence/migration.patch"
```

## Integration review

- The original storyboard instantiates the Swift `UIViewController` subclass by its explicit Objective-C name, `LoginViewController`. It inherits storyboard decoding and embeds a child `UIHostingController` in the existing empty scene. There were no storyboard controls, outlets or actions to remove.
- Home’s only edit is its imports. Home still assigns itself as delegate for the full-screen `ShowLogin` segue in `prepareForSegue:sender:`. The generated `LoginSample-Swift.h` declares the three no-argument selectors and a weak delegate. The SwiftUI completion captures the controller weakly and reads the delegate at action time. Home alone updates `loginResult` and dismisses.
- The SwiftUI view owns both strings. Username keeps capitalization and autocorrection off. Password remains secure. Both accessibility identifiers survive. Sign in synchronously calls the unchanged `LocalSignIn.accepts`. Cancel skips validation. The UI and delegate operate on the main actor without tasks or concurrency overrides.
- XcodeGen picked up `App/LoginViewController.swift` via the existing `App` source directory. The generated project diff changes only screen references and app Sources. Main.storyboard stays in Resources and LoginRouteTests.swift stays in the UI test target. A clean replay and regeneration matched the migrated files. The old header, implementation, imports and project entries are absent from app code and build inputs. The exported README still describes the original baseline and links to removed files.
- Both settings dumps showed module `LoginSample`, iOS 16.0 deployment and Swift 6.0 language mode. No bridging header, explicit strict-concurrency override or third-party dependency was introduced. Keep the storyboard runtime name, generated interface and delegate selectors synchronized while the Objective-C caller remains. The hosting controller and generated interface are continuing integration points. No temporary migration bridge remains.

## Limits and diagnostics

The sandbox initially denied simulator access. The runs used host simulator access. Xcode skipped App Intents metadata extraction, reported an unavailable debugger version and logged failed launch measurement events. No Swift concurrency diagnostics appeared. Whole-run token usage was unavailable.

Physical devices, the iOS 16 runtime, other simulator configurations, Release, repeated presentations within one launch, rapid taps and visual parity were unverified. This trial did not exercise dirty app isolation, cross-host recovery or a comparison without the skill.
