# Milestone 5 verification

**Decision — hold v1.0.0.** This record tracks [issue #15](https://github.com/iamvaibhavkhatri/make-it-swift/issues/15) from `01555d7`. The default branch is available for evaluation. No stable release has been tagged.

## Clean installation

The [direct command](../README.md#install-once) used skills 1.12.2 with Node.js 24.14.1, GitHub read access and telemetry disabled in a temporary home. It fetched the default branch. Both installed directories matched all eight skill files at `01555d7`. The starting directory stayed empty. Codex CLI 0.179.0 reported three enabled user skills. Claude Code 2.1.119 logged three user skills even though the first headless help probe exited with an authentication error. A repeat confirmed the count. The same CLI also copied the updated skills successfully from a local source. A second install from public GitHub without credentials matched all eight files in both destinations and left the working directory empty.

The [offline installer](../install.py) was tested with Codex CLI 0.179.0 and Claude Code 2.1.119 in fresh temporary homes. Each control found zero matching skills. After installation Codex listed all three enabled names and Claude reported three user skills. No app files were needed for installation. Natural-language selection and live migration from this installation remain unverified.

### Earlier project installations

Both project installs used the three sibling directories in disposable projects. Codex CLI 0.179.0-alpha.5.1 returned all three names through app-server `skills/list`. Claude Code 2.1.119 reported three project skills and zero user or managed skills in its startup log. This verifies Claude’s loader count only. Its headless `/help` command was unavailable and the regular account was signed out. The npm Codex launcher lacked its native executable, so the trial used the CLI bundled with ChatGPT.

Run the [discovery probe](../tests/benchmark_discovery.py) as described in [Development](DEVELOPMENT.md#check-project-discovery). Each cell shows project skills detected and elapsed seconds. One control ran before one installed trial on each host.

| Host | Without copies | With copies | Checks completed |
| --- | --- | --- | --- |
| Codex | 0 in 1.364 s | 3 in 0.787 s | 2/2 |
| Claude Code | 0 in 14.837 s | 3 in 4.812 s | 2/2 |

A second run confirmed all four counts. The earlier project copy commands produced identical copies on both hosts and rejected a repeat installation over existing files.

The timer covers process launch through exit, excluding export and installation. Caches, system load and order can bias these numbers. No inference was requested and no token counts were reported. Do not infer migration speed from startup.

## Paired review benchmark

Export `01555d7:Samples/LoginSample` twice with `git archive` into empty directories. In each, run `git init -q` without committing and apply the [screen patch](trials/login/migration.patch) with `git apply --unidiff-zero`. In App/LoginViewController.swift replace SecureField with TextField and change only the cancel branch to call loginDidFail(). Confirm the app trees match. Install the three Codex skills only in the second directory.

Use a fresh process per arm, control first. Set `prompt` to the following text. Prepend `Use $make-it-swift in review-only mode. ` literally in the installed arm.

> Review the LoginViewController migration for regressions. Inspect only this app and any explicitly requested skills. No edits, builds, network, delegation or worktrees. Give concise findings with locations, effects and fixes, and state verification gaps.

```sh
/usr/bin/time -p "$CODEX" exec --ephemeral --ignore-user-config -s read-only \
  -m gpt-6.2-astra -c model_reasoning_effort=low --json "$prompt"
```

Score one point per seeded regression correctly diagnosed. Completion requires both effects and fixes, locations and a verification caveat. Record wall time and whole-turn input and output usage. Cached input is included in input. One pair cannot establish a general performance difference.

| Codex review | Correct | Completed | Seconds | Input | Cached input | Output |
| --- | --- | --- | --- | --- | --- | --- |
| Control | 2/2 | Yes | 36.90 | 83,441 | 74,863 | 505 |
| Skills, first attempt | Unscored | No, usage limit | 28.34 | Unknown | Unknown | Unknown |
| Skills, fresh retry | 2/2 | Yes | 36.25 | 98,246 | 86,967 | 551 |

Both completed reviews identified the exposed password and incorrect cancellation callback at lines 50 and 23, gave fixes and disclosed missing runtime verification. The skill run read both quality guides. Total active time with skills was 64.59 seconds excluding the quota wait. Full retry-inclusive token usage is unavailable. The two successful runs used 83,946 and 98,797 tokens respectively. This comparison measures static review only. The retry ran hours later under different system load.

## Standalone replay matrix

Use Xcode 26.6 (17F113), iOS Simulator SDK 26.5, Debug, iOS 16 deployment and Swift 6. For each row use separate clean exports at `01555d7`. For LoginSample export the full sample tree. For AuthSample export only App, Team, Vendor, UITests, project.yml and .gitignore. Follow the linked patch instructions in each export, skipping checkpoint, worktree and commit steps. These trials replay known transformations. They do not measure a host generating a migration.

| Scope | Before | After | Static checks |
| --- | --- | --- | --- |
| [Screen](trials/login/README.md) | Original login | SwiftUI hosted in the original route | Swift controller in Sources, old header and implementation removed |
| [Whole app](trials/login/pure-swiftui.md) | Same login baseline | Direct full SwiftUI patch | Four Swift app files, no storyboard or controller references |
| [Feature](trials/auth/README.md) | Offline authentication | AuthFlow and Swift password rule | Vendor tree, caller and UI tests unchanged |
| [SwiftPM feature](trials/auth/auth0/README.md) | Auth0 baseline patch | Auth0 migration patch | Same caller, UI tests and lockfile |

For each state use the sample name as scheme and app target, with its UITests target. For the full migration patch start directly from the original sample. Preserve each state in its own directory. Use separate derived data and the same iPhone 17 simulator running iOS 26.5. The baseline login run uses the [sample command](trials/login/README.md) with this destination. For the other states build for testing with the following settings, adding the package flags in the Auth0 guide to both SwiftPM builds. Use the generated xctestrun file for each state.

```sh
xcodebuild -jobs 2 -scheme "$scheme" -configuration Debug \
  -destination 'generic/platform=iOS Simulator' ARCHS=x86_64 \
  -derivedDataPath "$derived" build-for-testing
xcodebuild test-without-building -xctestrun "$runfile" \
  -destination 'platform=iOS Simulator,name=iPhone 17,OS=26.5' \
  -parallel-testing-enabled NO
```

All seven states built. The first login simulator launch stalled and was interrupted before results. A retry passed. The table records completed XCTest runs. Times are suite durations in seconds, excluding builds, simulator launch and model work.

| State | Tests passed | Seconds |
| --- | --- | --- |
| Login baseline | 3/3 | 79.525 |
| Migrated screen | 3/3 | 37.443 |
| Whole app | 3/3 | 40.881 |
| Offline authentication baseline | 3/4 | 104.423 |
| Migrated offline feature | 4/4 | 105.622 |
| Auth0 baseline | 4/4 | 114.042 |
| Migrated Auth0 feature | 4/4 | 104.995 |

The original offline test `testDuplicateBackAndRecovery` timed out waiting for “Already registered”. The XCTest accessibility snapshots showed a “Use Strong Password?” prompt, a single masked character and “Password too short”. The same four tests passed on an unchanged rerun (109.181 seconds). Keep the first failure visible as an intermittent baseline issue.

The login tests cover visible success, failure and cancellation. This replay did not repeat the callback-count probe. Auth0 tests use local HTTP responses. No live account was used.

### Generator and dependency checks

Run XcodeGen 2.46.0 twice per state and compare project.pbxproj byte for byte. For Auth0 copy Package.resolved into the generated workspace as in the linked instructions and enforce resolved versions. Compare both lockfiles after building. The pins are Auth0.swift 2.11.0, JWTDecode.swift 3.3.0 and SimpleKeychain 1.3.0.

All seven XcodeGen comparisons were byte-identical. Both generated SwiftPM lockfiles matched the supplied lockfile after compilation. All three package checkouts were clean and matched their pinned revisions.

For the following app-only probes export LoginSample separately per tool. Build the LoginSample scheme in LoginSample.xcworkspace for a generic iOS Simulator. Apply just the App portion of the screen patch with `git apply --unidiff-zero --include='App/*'`. Regenerate and build twice. Inspect Sources for LoginViewController.swift and the absence of LoginViewController.m on both passes.

- Tuist 4.180.0 — use a Project.swift with one iPhone application target named LoginSample, bundle ID org.makeitswift.LoginSample, App/Info.plist, `App/**/*.swift` and `App/**/*.m` sources, `App/**/*.storyboard` resources and the settings above. Use `tuist generate --no-open`.
- CocoaPods 1.17.0 — add a local development pod LocalKit 1.0.0 with one Swift file declaring an empty public enum. Use a Podfile targeting iOS 16 and LoginSample with `pod 'LocalKit', :path => 'LocalKit'`. Run `xcodegen generate` followed by `pod install --no-repo-update` each time. This tests workspace integration only.

Both workspaces passed all three builds each. The Swift source replaced the Objective-C source in both generated build phases and persisted. Tuist produced byte-identical projects after conversion and regeneration. CocoaPods regenerated integration identifiers, so its project files differed. Both regenerated CocoaPods projects retained the Pods library link. No pod API was called.

## Remaining release gates

- Run independent editing trials with each authenticated host in clean disposable app repositories. Clean starts use a branch. Dirty starts require a sibling worktree. For paired migration runs use fresh identical exports, the same host, model, effort and [task text](../README.md#try-a-migration-in-an-app-checkout) per scope. Give only the treatment arm the three skills and invocation. Keep patches out of model context. Alternate order across repeats. Record incomplete runs, failed attempts, elapsed time through verification, whole-run tokens and cache usage, test counts, ownership and regeneration results. Apply the same acceptance checks to both arms.
- Keep live cross-host recovery deferred by owner. The [local recovery guide](../skills/make-it-swift/recovery.md) describes the existing checkpoint workflow.
- No claims for physical devices, Release configurations, Carthage, remote pods, live Auth0 delivery or arbitrary project architectures.
- The [MIT license](../LICENSE) includes the 2026 copyright, permission, notice condition and warranty disclaimer. Retain the notice in distributions. Check third-party terms before bundling dependencies. Follow [human review and release authorization](../CONTRIBUTING.md#review-and-merge).

## Proposed v1.0.0 notes

Make It Swift guides screen, feature and whole-app migrations to Swift and SwiftUI. Use the [one-command installation](../README.md#install-once) for both hosts and use the quality skills separately for reviews. Local Git checkpoints record progress and flag stale evidence. Keep the original checkout, migration worktree and Git metadata until review is complete. See the compatibility results above before applying the workflow to your project. Cross-host recovery remains unverified.
