# Password recovery with Auth0.swift

This follow-up to the [offline trial](../README.md) exercises the real Auth0.swift package in both the Objective-C and SwiftUI flows. Only the HTTP service is simulated. No tenant, credentials, network request to Auth0 or reset email is needed. SwiftPM needs access to the package repositories for the first build.

## Reproduce in an export

Export the same authentication sample to a fresh repository, including its initial commit. Check the starting tree with `git rev-parse 'HEAD^{tree}'`. Expect `71f53c03c4e57b7064e55fb7493bc720477fdaf2`. Set `trial` to this guide’s absolute directory and `helper` as in [local checkpoints](../../../../skills/make-it-swift/recovery.md). Run all commands in the standalone app.

The [baseline patch](baseline.patch) replaces the simulated framework with the pinned Auth0 dependency **before** migration. It adds a Swift client, a temporary Objective-C adapter and a session-local URLProtocol. Create a local fixture baseline and verify its tree is `592efe7cbe00914ac3a124475b10ac3b3dc20a12`.

```sh
git apply --check "$trial/baseline.patch"
git apply "$trial/baseline.patch"
git add App Vendor project.yml Package.resolved
git -c user.name=Fixture -c user.email=test@example.invalid commit -m "Auth0 baseline"
git rev-parse 'HEAD^{tree}'
git --no-optional-locks status -sb
git rev-parse HEAD
python3 "$helper" list
python3 "$helper" start-feature App/Auth Team
```

Confirm the migration branch and checkout. Set `packages` to a fresh absolute directory outside the app and keep it for both runs. XcodeGen projects are ignored, so restore the tracked lockfile after generation. Use these steps for each run.

```sh
xcodegen generate
lock=AuthSample.xcodeproj/project.xcworkspace/xcshareddata/swiftpm/Package.resolved
mkdir -p "$(dirname "$lock")"
cp Package.resolved "$lock"
xcodebuild -jobs 2 -scheme AuthSample -configuration Debug \
  -destination 'platform=iOS Simulator,name=iPhone 17 Pro,OS=26.5' \
  -parallel-testing-enabled NO -derivedDataPath "$(mktemp -d)" \
  -clonedSourcePackagesDirPath "$packages" -onlyUsePackageVersionsFromResolvedFile test
cmp Package.resolved "$lock"
for repo in "$packages"/checkouts/*; do
  git -C "$repo" rev-parse HEAD
  git -C "$repo" status --porcelain --untracked-files=all
done
```

Compare revisions with the tracked pins and confirm empty status for every checkout. Save the baseline and dependency map. Apply [migration.patch](migration.patch) with `git apply --check "$trial/migration.patch"` and `git apply "$trial/migration.patch"`. Save progress, repeat the build above and review the combined diff and generated project. Check that the tests, caller, transport, dependency declaration and package pins are unchanged. Save the results and confirm resume reports no drift.

## What the tests establish

The feature sends a password reset through the SDK’s async API. ResetTransport checks POST, the exact URL under fixture.invalid, client ID, connection and email in the JSON body. The demo address gets HTTP 200 with plain text. The unknown address gets HTTP 400 with JSON. The adapter translates only an Auth0 rejection with status 400 into the expected recovery error. Transport failures and malformed requests produce a distinct unexpected error, so they cannot satisfy the rejection assertion.

## Developer handoff

The app developer owns RecoveryClient, package upgrades and any replacement. On upgrade review the resolved revisions, request fields, error types and task lifetime. Rerun both recovery cases and inspect the generated package links. Keep the local transport confined to this sample. For a real app use the intended tenant, client and database connection, review response messaging with the service owner and verify delivery in a controlled integration environment. The fixture’s per-address responses are test inputs and make no claim about actual account existence.

## Local verification

Codex with GPT-6 ran AuthSample and AuthSampleUITests on an iPhone 17 Pro simulator with iOS 26.5, Xcode 26.6 (17F113), simulator SDK 26.5 and XcodeGen 2.46.0. The app compiled in Swift 6 mode for iOS 16 in both fresh Debug builds.

| Journey | Objective-C baseline | SwiftUI conversion |
| --- | --- | --- |
| Duplicate account, Back, cleared password and Auth0 success | Passed | Passed |
| Invalid email, Auth0 rejection, Back and cancellation | Passed | Passed |
| Login retry, reopening and cancellation | Passed | Passed |
| Five and six UTF-16 units at registration | Passed | Passed |

The lockfile matched byte for byte. Auth0.swift 2.11.0, JWTDecode.swift 3.3.0 and SimpleKeychain 1.3.0 remained at the exact revisions in the baseline patch. Every package checkout was clean before and after. Regeneration preserved package links. Both patches replayed on a second export and reproduced the sources and generated project. Checkpoint generation five resumed without drift. The migration stayed uncommitted.

Swift and SwiftUI review confirmed reuse of AccountEmail, ActionButton, SecureField and the existing async RecoveryClient implementation. The migrated feature drops RecoveryBridge, the controller, representable and bridging header. PasswordRule uses SwiftUI and Swift throughout. The form disables input during recovery and checks cancellation before delivering results. Delayed replies, cancellation of the underlying SDK request, exact callback counts, VoiceOver, live tenant behavior and email delivery were not tested. Whole-run token counts were unavailable.
