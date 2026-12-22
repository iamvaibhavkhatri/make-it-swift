# Authentication baseline

This offline fixture exercises an entire feature. The SwiftUI home view passes an email to a full-screen Objective-C controller and owns dismissal and the result. Register and Forgot password keep the edited email, clear errors and discard the password on every route change. Reopening starts with the home email. The sample never creates accounts, stores credentials or sends email. Use only fictional inputs.

| Path | Ownership and behavior |
| --- | --- |
| App/Auth | Team feature. Login accepts `demo@example.com` and `secret`. Every submit requires an email containing `@`. |
| Team | In-scope password hint and registration rule. Count UTF-16 code units and reject lengths below six. Reject the demo address after checking length. |
| App/AuthSample.swift | Out-of-scope caller and reusable AccountEmail and ActionButton controls. The email field is plain text. Passwords require secure entry. |
| Vendor | Simulated external RecoverySDK framework. Only the demo address succeeds. Treat the implementation and framework settings as read-only. |
| UITests | Login retry, cancellation and reopening, registration boundary, duplicate account, recovery success and rejection, invalid email and Back. |

## Run outside the tool repository

From this directory, export the inputs into an empty temporary directory. Keep the generated project disposable. The local commit establishes the starting point for isolation.

```sh
trial=$(mktemp -d)
cp -R App Team Vendor UITests project.yml .gitignore "$trial"
cd "$trial"
git init -b main
git add App Team Vendor UITests project.yml .gitignore
git -c user.name=Fixture -c user.email=test@example.invalid commit -m baseline
xcodegen generate
xcodebuild -scheme AuthSample -configuration Debug \
  -destination 'platform=iOS Simulator,name=iPhone 17 Pro,OS=26.5' \
  -parallel-testing-enabled NO test
```

Use XcodeGen and an installed simulator. Repeat generation and the same suite with fresh build products after conversion. Compare vendor files and framework configuration against the export. Inspect the app target separately for obsolete source membership and bridging headers.

## Baseline result

All four AuthTests passed on an iPhone 17 Pro simulator running iOS 26.5 with Xcode 26.6, XcodeGen 2.46.0, Swift 6 and an iOS 16 deployment target. The simulator suite checks visible outcomes. It does not count callback invocations or test a live service. The exported Git tree was `71f53c03c4e57b7064e55fb7493bc720477fdaf2` before generation.

During fixture development the home field held an email while the presented controller received an empty value. LoginRequest now captures the address at presentation. The tests select the presented email by identifier and handle the simulator’s strong-password suggestion when it appears. Check these two inputs first if another simulator reports unexpected validation errors.
