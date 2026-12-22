# Authentication feature trial

Use the authentication sample from issue #11. The trial patch requires that baseline and can be reviewed independently of the skill. Export the app sources, tests, vendor framework, generator spec and ignore file to a separate repository as described in the sample README. Never apply this patch to the tool.

For a real third-party SDK with local HTTP responses, see the separate [Auth0 trial](auth0/README.md). Its patches start from the original export.

## Reproduce

1. In the standalone app, record status and HEAD. Follow the [recovery guide](../../../skills/make-it-swift/recovery.md). Start one session with `python3 "$helper" start-feature App/Auth Team`. Confirm the branch and worktree. For an independent trial give the host the feature request in the [project guide](../../../README.md) and keep the patch out of its context.
2. Generate the project with XcodeGen. Run the AuthSample Debug tests using fresh derived data. Save the baseline and ownership map. For an exact replay, use `git apply --check "$patch"` and `git apply "$patch"` with the absolute path of [migration.patch](migration.patch). Save progress again.
3. Regenerate, rerun the suite under matching conditions and compare the generated build phases. Confirm `git diff --exit-code HEAD -- Vendor UITests App/AuthSample.swift` and check for untracked additions there. Compare the RecoverySDK target and dependency in project.yml. Inspect App and Team for leftover UIKit, Objective-C, bridge declarations and disconnected sources. Resume once and compare the saved state with the working tree.

## Ownership review

| Boundary | Evidence and maintenance |
| --- | --- |
| Home → AuthFlow | Home still seeds the email, owns the full-screen cover and accepts a result string. AuthFlow owns transient state and clears password and error on route changes. Keep the caller contract when changing navigation. |
| SwiftUI controls | Home already uses AccountEmail and ActionButton. AuthFlow reuses both. AccountEmail disables capitalization and correction but exposes plain text. Use a native SecureField for the password. No existing form covered all routes. |
| Team → registration | PasswordRule now renders the hint in SwiftUI and checks UTF-16 length in Swift to match NSString. Recheck five and six units and duplicate-account precedence when changing policy. |
| RecoveryClient → RecoverySDK | The app developer owns the Swift adapter, SDK selection, upgrades and replacement. The offline framework returns a synchronous Boolean. On upgrade check imports, return type and threading, rebuild, and rerun accepted and unknown address tests. Revisit cancellation and late replies before adopting an asynchronous provider. The fixture cannot prove network delivery or provider configuration. |

## Local results

Codex with GPT-6 used Xcode 26.6 (17F113), XcodeGen 2.46.0, the iOS 26.5 simulator SDK and an iPhone 17 Pro simulator on iOS 26.5. Both runs used the AuthSample scheme and app, RecoverySDK and AuthSampleUITests targets in Debug, Swift 6 and an iOS 16 deployment target. The standalone baseline tree was `71f53c03c4e57b7064e55fb7493bc720477fdaf2`. Use a different empty derived data directory for each run.

```sh
xcodegen generate
xcodebuild -jobs 2 -scheme AuthSample -configuration Debug \
  -destination 'platform=iOS Simulator,name=iPhone 17 Pro,OS=26.5' \
  -parallel-testing-enabled NO -derivedDataPath "$(mktemp -d)" test
```

| Journey | Baseline | Converted |
| --- | --- | --- |
| Login rejection, retry, success, reopen, cancel | Passed | Passed |
| Five-unit rejection and six-unit registration | Passed | Passed |
| Duplicate account, Back, cleared password, accepted recovery | Passed | Passed |
| Invalid email, rejected recovery, Back and cancel | Passed | Passed |

Earlier fixture runs encountered runner launch failures, a missing home email and a strong-password prompt. The final fixture captures a presentation request, identifies the feature field and handles the prompt. Both comparison runs used identical tests.

Swift and SwiftUI inspection passed for the mapped scope. The main-actor view handles every route and uses one completion path per terminal action. No Swift concurrency diagnostics appeared. Source and generated project inspection found no remaining team UIKit or Objective-C implementation. The controller, representable and bridging header were removed. Vendor sources matched byte for byte and the regenerated framework references were unchanged. The nine-file patch replayed on a fresh export. A separate resume read generation five without drift. Changes stayed uncommitted.

Exact callback counts, non-ASCII boundary inputs at runtime, small screens, larger text, VoiceOver, live third-party integration and cross-host recovery remain unverified. Whole-run token counts were unavailable.
