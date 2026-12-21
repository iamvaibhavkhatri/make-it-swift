# Local development

A text editor and Git are enough to review documentation. The [login sample](../Samples/LoginSample/README.md) includes an Xcode project and UI tests. The planned migration tool has no install, build or benchmark command yet.

## Review documentation locally

1. Run `git status --short --branch --untracked-files=all` to confirm the branch and inventory new files. Inspect untracked files directly because ordinary diffs omit them.
2. Review tracked changes with `git diff` and staged changes with `git diff --cached`. For tracked edits, use `git diff --check` and `git diff --cached --check` to catch whitespace errors.
3. Preview headings, tables, checklists and issue template metadata. Follow relative links from each source file, checking filename case. Confirm the Claude import points to the shared agent guide.
4. Compare status claims with the files present. Keep product plans in [Architecture](ARCHITECTURE.md), acceptance criteria in [Roadmap](ROADMAP.md) and actual changes in the [changelog](../CHANGELOG.md).
5. Check for secrets, private links and identifying local paths. Record checks performed, results and gaps for [human review](../CONTRIBUTING.md).

## Evidence for future implementation

Once implementation is authorized, document setup and recovery alongside the working components. Use reproducible sample apps with known starting revisions. Record the host, model, Xcode and SDK versions, target, scheme, configuration, deployment target and language mode. Include baseline and post-migration results, behavior checks and any unverified paths.

For benchmarks, compare the same sample and starting state with and without the skill. Hold the host, model, task and verification criteria constant. Publish enough setup detail to repeat each comparison. Report completion and check outcomes alongside whole-run token usage using the [handoff rules](ARCHITECTURE.md#5-hand-off-to-the-developer). A shorter run that leaves the migration incomplete must be identified as incomplete.
