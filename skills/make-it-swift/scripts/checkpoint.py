"""Local Git worktree and checkpoint operations shared by migration hosts."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import uuid


def git(root, *args):
    result = subprocess.run(
        ["git", "--no-optional-locks", *args], cwd=root,
        stdout=subprocess.PIPE, check=True,
    )
    return result.stdout


def value(root, *args):
    return os.fsdecode(git(root, *args).rstrip(b"\n"))


def common(root):
    return Path(value(root, "rev-parse", "--path-format=absolute", "--git-common-dir")).resolve()


def status(root):
    return git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all",
               "--ignore-submodules=none", "--no-renames")


def snapshot(root, base):
    head = value(root, "rev-parse", "HEAD")
    changes = status(root)
    if git(root, "ls-files", "--unmerged"):
        raise ValueError("Resolve index conflicts before continuing")
    digest = hashlib.sha256(changes)
    for option in ([], ["--cached"]):
        digest.update(git(root, "diff", "--binary", "--no-ext-diff", "--no-textconv",
                          *option, "--"))
    for entry in changes.split(b"\0"):
        if entry.startswith(b"?? "):
            path = root / os.fsdecode(entry[3:])
            mode = path.lstat().st_mode
            digest.update(str(mode).encode())
            if stat.S_ISLNK(mode):
                digest.update(os.fsencode(os.readlink(path)))
            elif stat.S_ISREG(mode):
                with path.open("rb") as stream:
                    for chunk in iter(lambda: stream.read(65536), b""):
                        digest.update(chunk)
            else:
                raise ValueError("Inspect unsupported untracked entry: " + str(path))
    files = git(root, "diff", "--name-only", "-z", "--no-renames", base, head, "--")
    return dict(head=head, fingerprint=digest.hexdigest(),
                committed=os.fsdecode(files).split("\0")[:-1],
                pending=os.fsdecode(changes).split("\0")[:-1])


def publish(folder, record):
    # Publish complete, immutable generations. Concurrent writers cannot replace one another.
    target = folder / ("%08d.json" % record["generation"])
    with tempfile.NamedTemporaryFile(dir=folder, mode="w", delete=False) as tmp:
        try:
            json.dump(record, tmp, sort_keys=True)
            tmp.flush()
            os.fsync(tmp.fileno())
            os.link(tmp.name, target)
        finally:
            os.unlink(tmp.name)


def latest(folder):
    if not re.fullmatch(r"[0-9a-f]{12}", folder.name) or folder.is_symlink():
        raise ValueError("Invalid checkpoint ID or directory")
    path = max(folder.glob("[0-9]" * 8 + ".json"), default=None)
    if not path or path.is_symlink():
        raise ValueError("Missing checkpoint for " + folder.name)
    record = json.loads(path.read_text())
    if (record["version"] != 1 or record["id"] != folder.name
            or record["branch"] != "migration/" + folder.name
            or record["generation"] != int(path.stem)):
        raise ValueError("Inconsistent checkpoint identity or unsupported version")
    if record["generation"] > 1:
        initial = json.loads((folder / "00000001.json").read_text())
        for field in ("id", "base", "scope", "branch", "worktree", "original"):
            if record[field] != initial[field]:
                raise ValueError("Migration identity changed since start")
    return record


def start(root, store, scope):
    source = Path(scope)
    if source.is_absolute() or ".." in source.parts or source.suffix != ".m":
        raise ValueError("Select one repository-relative .m path")
    excluded = status(root)
    base = value(root, "rev-parse", "--verify", "HEAD")
    if value(root, "cat-file", "-t", base + ":" + str(source)) != "blob":
        raise ValueError("Selection is not a tracked file")
    key = uuid.uuid4().hex[:12]
    branch = "migration/" + key
    work = root.with_name(root.name + "-migration-" + key) if excluded else root
    folder = store / key
    store.mkdir(exist_ok=True, mode=0o700)
    if excluded:
        if os.path.lexists(work):
            raise ValueError("Worktree path already exists")
        git(root, "worktree", "add", "-b", branch, str(work), base)
    else:
        git(root, "switch", "-c", branch, base)
    record = dict(version=1, id=key, generation=1, scope=str(source), base=base,
                  branch=branch, worktree=str(work), original=str(root), verified=[],
                  next="Trace contract and run baseline", checks=[], targets=[],
                  dependencies=[], bridges=[], state=snapshot(work, base))
    folder.mkdir(mode=0o700)
    publish(folder, record)
    return dict(checkpoint=record, excluded=os.fsdecode(excluded).split("\0")[:-1])


def inspect(record, store):
    work = Path(record["worktree"])
    if (not work.is_absolute() or work.resolve() != work
            or Path(value(work, "rev-parse", "--show-toplevel")).resolve() != work
            or common(work) != store.parent
            or value(work, "symbolic-ref", "--short", "HEAD") != record["branch"]):
        raise ValueError("Worktree, repository or branch mismatch")
    previous = record["state"]["head"]
    for commit in [record["base"], previous, *record["verified"]]:
        if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", commit):
            raise ValueError("Invalid commit ID")
        git(work, "merge-base", "--is-ancestor", commit, "HEAD")
    return snapshot(work, record["base"])


def run():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("start").add_argument("scope")
    commands.add_parser("list")
    commands.add_parser("resume").add_argument("id", nargs="?")
    save = commands.add_parser("save")
    save.add_argument("id")
    save.add_argument("generation", type=int)
    save.add_argument("--verified", action="store_true")
    args = parser.parse_args()
    if any(os.environ.get(k) for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR")):
        raise ValueError("Run from a normal checkout without Git path overrides")
    root = Path(value(".", "rev-parse", "--show-toplevel")).resolve()
    store = common(root) / "make-it-swift"
    if store.is_symlink():
        raise ValueError("Checkpoint directory must not be a symlink")
    if args.action == "start":
        return start(root, store, args.scope)
    if args.action == "list" or not args.id:
        folders = sorted(p for p in store.glob("*") if p.is_dir())
        if args.action == "list":
            return [dict(id=r["id"], scope=r["scope"], branch=r["branch"], next=r["next"])
                    for r in map(latest, folders)]
        if len(folders) != 1:
            raise ValueError("Use list and resume with one explicit ID")
        folder = folders[0]
    else:
        if not re.fullmatch(r"[0-9a-f]{12}", args.id):
            raise ValueError("Invalid migration ID")
        folder = store / args.id
    record = latest(folder)
    current = inspect(record, store)
    if args.action == "resume":
        return dict(checkpoint=record, current=current, stale=current != record["state"])
    if str(root) != record["worktree"] or args.generation != record["generation"]:
        raise ValueError("Wrong checkout or stale writer. Resume before saving.")
    details = json.load(sys.stdin)
    if snapshot(root, record["base"]) != current:
        raise ValueError("Checkout changed while saving. Resume and reconcile.")
    fields = {"checks", "targets", "dependencies", "bridges"}
    if (not isinstance(details, dict) or set(details) != fields | {"next"}
            or not isinstance(details["next"], str) or not details["next"].strip()
            or any(not isinstance(details[k], list)
                   or not all(isinstance(v, str) for v in details[k]) for k in fields)):
        raise ValueError("Supply the complete checkpoint summary")
    if args.verified:
        if current["pending"] or current["head"] == record["base"] or not details["checks"]:
            raise ValueError("Verified progress requires a clean new commit and check evidence")
        if current["head"] not in record["verified"]:
            record["verified"].append(current["head"])
    record.update(details, state=current, generation=args.generation + 1)
    publish(folder, record)
    return record


if __name__ == "__main__":
    try:
        print(json.dumps(run(), indent=2))
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        sys.exit("Checkpoint operation stopped. Inspect Git state before retrying. " + str(error))
