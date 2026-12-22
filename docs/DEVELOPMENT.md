# Local development

A text editor and Git are enough to review documentation. The [login sample](../Samples/LoginSample/README.md) includes an Xcode project and UI tests. The [three skills](../README.md#choose-a-skill) have no build step.

## Review documentation locally

1. Run `git status --short --branch --untracked-files=all` to confirm the branch and inventory new files. Inspect untracked files directly because ordinary diffs omit them.
2. Review tracked changes with `git diff` and staged changes with `git diff --cached`. For tracked edits, use `git diff --check` and `git diff --cached --check` to catch whitespace errors.
3. Preview headings, tables, checklists and issue template metadata. Follow relative links from each source file, checking filename case. Confirm the Claude import points to the shared agent guide.
4. Compare status claims with the files present. Keep product plans in [Architecture](ARCHITECTURE.md), acceptance criteria in [Roadmap](ROADMAP.md) and actual changes in the [changelog](../CHANGELOG.md).
5. Check for secrets, private links and identifying local paths. Record checks performed, results and gaps for [human review](../CONTRIBUTING.md).

## Review the skills

Run the skill-creator validator from the repository root with Python 3 and PyYAML, replacing the placeholder with the local skill-creator directory.

```sh
for skill in skills/make-it-swift skills/swift-quality skills/swiftui-quality
do
  python3 "<skill-creator>/scripts/quick_validate.py" "$skill" || exit 1
done
```

Confirm both sibling links resolve from the migration skill. For standalone reviews, check that neither quality skill requires a migration. Try a mixed project with an existing username field and a visually masked plain text control. Expect reuse of a compatible username field and a real secure input for the password.

Check the migration procedure against the [login baseline](../Samples/LoginSample/README.md) at `eed252f` without modifying the fixture. The validator checks structure only. Trace these requirements before a separate migration trial.

- Follow `Main.storyboard` from `HomeViewController` through the full-screen `ShowLogin` segue. The caller sets the weak delegate in `prepareForSegue:sender:` and owns dismissal and the `loginResult` label.
- Preserve the three `LoginDelegate` selectors from `LoginViewController.h`, the existing `LocalSignIn` check, the username field and the secure password field. Check that `LoginRouteTests` still exercises the original route and returns to **Open login** each time.

| Input or action | Expected callback | Result on the caller |
| --- | --- | --- |
| `demo` / `1234`, Sign in | `loginDidSucceed` | Signed in |
| `demo` / `1235`, Sign in | `loginDidFail` | Invalid credentials |
| Cancel with empty fields | `loginDidCancel` | Login cancelled |

The UI tests assert the visible results. Check callback wiring and count separately. For the trial, verify that XcodeGen still picks up the replacement through the `App` source directory in `project.yml` and that the old implementation and its build references are gone after regeneration. Retain iOS 16 and Swift 6.

## Evidence for future implementation

Once implementation is authorized, document setup and recovery alongside the working components. Use reproducible sample apps with known starting revisions. Record the host, model, Xcode and SDK versions, target, scheme, configuration, deployment target and language mode. Include baseline and post-migration results, behavior checks and any unverified paths.

For benchmarks, compare the same sample and starting state with and without the skill. Hold the host, model, task and verification criteria constant. Publish enough setup detail to repeat each comparison. Report completion and check outcomes alongside whole-run token usage using the [handoff rules](ARCHITECTURE.md#5-hand-off-to-the-developer). A shorter run that leaves the migration incomplete must be identified as incomplete.
