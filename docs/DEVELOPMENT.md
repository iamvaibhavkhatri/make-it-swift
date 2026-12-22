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

## Check a feature

Follow the [authentication trial](trials/auth/README.md) on an exported copy. Check that both quality skills apply to the complete route matrix and that dependency ownership survives a checkpoint. Compare the vendor inputs, team component and generated build phases separately. Repeat with the [Auth0 trial](trials/auth/auth0/README.md) to check a pinned Swift package and asynchronous recovery.

## Evidence for future implementation

Document setup and recovery alongside the working components. Use reproducible sample apps with known starting revisions. Record the host, model, Xcode and SDK versions, target, scheme, configuration, deployment target and language mode. Include baseline and post-migration results, behavior checks and any unverified paths.

For benchmarks, compare the same sample and starting state with and without the skill. Hold the host, model, task and verification criteria constant. Publish enough setup detail to repeat each comparison. Report completion and check outcomes alongside whole-run token usage using the [handoff rules](ARCHITECTURE.md#5-hand-off-to-the-developer). A shorter run that leaves the migration incomplete must be identified as incomplete.

## Test isolation and recovery

Run `python3 tests/test_checkpoint.py -v` from the tool root. The tests invoke the [checkpoint helper](../skills/make-it-swift/scripts/checkpoint.py) in disposable Git repositories only. They create local fixture commits. No iOS build or host account is required.

The checkpoint suite covers screen, feature and whole-app sessions. The feature test starts from a dirty checkout, rejects invalid anchors before creating a session, preserves scope after deleting a component and detects drift. Five original tests passed locally with Python 3.9.6 and Git 2.50.1. They covered clean and dirty starts, original file and index preservation, verified history, interruption, stale writers, file drift, checkout identity, missing worktrees, multiple records and damaged metadata.

In a separate export of the login fixture from `5902d57`, the trial staged a README edit, added a second unstaged edit to the same file and left a new file untracked. The migration worktree received only the committed fixture. The [screen patch](trials/login/migration.patch) produced a five-file trial commit. An edit to the replacement Swift file after saving made resume report stale state. A repeated reverse patch check failed as expected. After removing the synthetic edit, XcodeGen regeneration and the patch check matched again. The original index and both local files remained byte-identical. The trial exercised Git recovery without repeating the simulator suite.

### Test a whole app

Run the [whole-app trial](trials/login/whole-app.md) from the bridged screen export. Compare compiler invocations for both the app and UI tests. Check the controller removal against generated references as well as sources. Resume from the original checkout and compare the recorded fingerprint and original file and index checksums.

Seven checkpoint tests passed locally. The app case rejects a missing inventory, dropped targets, incomplete rows, surviving bridges, unknown language modes and recorded team legacy code. It also checks separate external and gap evidence, stale results and reopening a completed session. These tests validate host-supplied summaries. Source and target discovery still require review.

### Check project discovery

For the [direct installation](../README.md#install-once), use an empty working directory and temporary HOME with no custom host paths. Keep Git authentication available for private access. Disable telemetry for private trials. Compare both installed trees to the remote revision’s skills, then open an independent app in each host and check user-level discovery. The GitHub command always tests the remote default branch. To test local edits, substitute the absolute tool directory for the repository name.

Run `python3 tests/test_install.py -v` to check both destinations, host selection, repeat installs and conflict protection. Run `python3 tests/benchmark_discovery.py --user` to check the [offline installer](../install.py) through both host loaders in temporary homes. Neither command installs into your account.

Run `python3 tests/benchmark_discovery.py` with both CLIs installed. Set `CODEX` to an alternate executable if needed. The probe exports LoginSample at `01555d7` and copies the current skill directories into fresh temporary projects. It requires that revision locally. See [results and scope](RELEASE.md). The checkpoint suite above creates worktrees and must be skipped when they are disallowed.

### Live handoff deferred

1. Export a fresh standalone app using the [login trial](trials/login/README.md) setup through the baseline commit. Keep the original fixture intact. Add staged, unstaged and untracked work in that standalone app. Record the original index and file checksums before migration.
2. In Codex, request the screen conversion using the shared skill and authorize local fixture commits only. Verify a working unit, record its commit and checkpoint, then interrupt during subsequent work.
3. Change a test input in the migration worktree. In Claude Code, open the original app and request resume using the same skill installation. Confirm the host discovers the existing worktree and identifies stale results without a pasted transcript. Verify it repeats the affected check and retains the earlier commit.
4. Compare the original index and files again, review the migration diff against the recorded base and confirm the checkpoint directory is outside tracked files. Record both hosts, app settings, checks and any gaps.

The local trial used separate Python processes. Claude Code reported no authenticated session, so a live cross-host transfer is pending.
