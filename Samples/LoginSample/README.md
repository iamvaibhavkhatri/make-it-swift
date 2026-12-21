# Login sample

This is the starting point for the Milestone 1 screen migration. Keep the Objective-C login screen in place for the baseline. The fixture uses local data only.

## Run the sample

Open `LoginSample.xcodeproj` in Xcode, select the shared `LoginSample` scheme and an iPhone simulator, then run. The project is included. No package installation or account is required.

Start at **Signed out** and tap **Open login**. Each action dismisses the login screen and updates the label on the original screen.

| Action | Expected result |
| --- | --- |
| Enter `demo` and `1234`, then tap **Sign in** | Signed in |
| Enter `demo` and `1235`, then tap **Sign in** | Invalid credentials |
| Tap **Cancel** without entering anything | Login cancelled |

[HomeViewController.m](App/HomeViewController.m) performs the `ShowLogin` segue in [Main.storyboard](App/Main.storyboard) and assigns itself as the [delegate](App/LoginViewController.h). [LoginViewController.m](App/LoginViewController.m) calls [LocalSignIn.swift](App/LocalSignIn.swift) for credential checks. Only the caller dismisses the screen and displays the callback result.

## Repeat the checks

Run Product → Test or use this command from the repository root with the indicated simulator installed.

```sh
cd Samples/LoginSample
xcodebuild test -project LoginSample.xcodeproj -scheme LoginSample \
  -configuration Debug -destination 'platform=iOS Simulator,name=iPhone 17,OS=26.5' \
  -parallel-testing-enabled NO
```

[LoginRouteTests.swift](UITests/LoginRouteTests.swift) launches the app separately for each row. Relaunch to reset the displayed result. If the project needs rebuilding from its definition, preserve any manual project edits first. Run `xcodegen generate` beside [project.yml](project.yml) with XcodeGen 2.46.0 to recreate the project, shared scheme and Info.plist. Make lasting project configuration changes in the spec.

## Baseline evidence

The sample was added locally on top of `709e25c`. That parent revision does not contain the sample. Record the committed sample revision before starting the migration.

- Host and model — Codex, GPT-6 on macOS 26.6.2
- Toolchain — Xcode 26.6 (17F113), iOS Simulator SDK 26.5
- Scheme and targets — LoginSample, LoginSampleUITests, Debug, Swift 6, iOS 16.0 deployment target
- Result — Debug build succeeded on iPhone 17 Simulator, iOS 26.5. All three UI tests passed with zero failures. Xcode logged skipped App Intents metadata extraction and an unavailable debugger version during the run.
- Unverified — physical devices, other runtimes, Release builds and post-migration behavior.
