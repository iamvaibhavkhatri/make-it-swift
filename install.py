"""Install the three bundled skills for the current user."""
import argparse
import os
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent
NAMES = ("make-it-swift", "swift-quality", "swiftui-quality")


def payload(name):
    files = ("SKILL.md", "agents/openai.yaml")
    if name == "make-it-swift":
        files += ("recovery.md", "scripts/checkpoint.py")
    return {file: (ROOT / "skills" / name / file).read_bytes() for file in files}


def install(host):
    home = Path.home()
    paths = {
        "codex": home / ".agents" / "skills",
        "claude": Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude").expanduser() / "skills",
    }
    roots = set(paths.values()) if host == "both" else {paths[host]}
    pending = {}
    for root in sorted(roots):
        if not root.is_absolute():
            raise ValueError("Use an absolute CLAUDE_CONFIG_DIR.")
        for name in NAMES:
            dest = root / name
            files = payload(name)
            if not dest.exists() and not dest.is_symlink():
                pending[dest] = files
            elif dest.is_symlink() or not dest.is_dir() or any(
                (dest / file).is_symlink() or not (dest / file).is_file()
                or (dest / file).read_bytes() != data for file, data in files.items()
            ):
                raise ValueError(f"Conflict at {dest}. Back it up and move it aside before retrying.")

    created = []
    try:
        for dest, files in pending.items():
            dest.mkdir(parents=True)
            created.append(dest)
            for file, data in files.items():
                target = dest / file
                target.parent.mkdir(exist_ok=True)
                target.write_bytes(data)
    except BaseException:
        for dest in reversed(created):
            shutil.rmtree(dest, ignore_errors=True)
        raise

    for root in sorted(roots):
        print(f"Three skills ready in {root}")
    print('Open a new session in your iOS app and say "Make it Swift".')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", choices=("codex", "claude", "both"), default="both")
    try:
        install(parser.parse_args().host)
    except (OSError, ValueError) as error:
        sys.exit(f"Installation failed. {error}")
