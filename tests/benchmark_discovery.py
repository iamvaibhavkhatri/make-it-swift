"""Measure local skill discovery, without asking either host for a migration."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from threading import Timer
import time

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {"make-it-swift", "swift-quality", "swiftui-quality"}


def codex(app, user):
    home = app.parent / "home"
    requests = [
        dict(id=1, method="initialize", params=dict(clientInfo=dict(name="trial", version="1"))),
        dict(method="initialized"),
        dict(id=2, method="skills/list", params=dict(cwds=[str(app)], forceReload=True)),
    ]
    with subprocess.Popen(
        [os.environ.get("CODEX", "codex"), "app-server"], cwd=app,
        env=dict(os.environ, HOME=str(home), CODEX_HOME=str(home / ".codex")),
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
    ) as host:
        timeout = Timer(90, host.kill)
        timeout.start()
        try:
            for request in requests:
                print(json.dumps(request), file=host.stdin, flush=True)
            for line in host.stdout:
                reply = json.loads(line)
                if reply.get("id") == 2:
                    data = reply["result"]["data"][0]
                    if data["errors"]:
                        raise RuntimeError(data["errors"])
                    scope = "user" if user else "repo"
                    names = {s["name"] for s in data["skills"]
                             if s["enabled"] and s["scope"] == scope}
                    return len(names & SKILLS)
            raise RuntimeError("No skills/list reply")
        finally:
            timeout.cancel()
            host.terminate()


def claude(app, user):
    home = app.parent / "home"
    log = app.parent / "debug.log"
    subprocess.run(
        ["claude", "-p", "/help", "--debug-file", str(log)], cwd=app,
        env=dict(os.environ, HOME=str(home), CLAUDE_CONFIG_DIR=str(home / ".claude"),
                 CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1"),
        stdout=subprocess.DEVNULL, timeout=90, check=True,
    )
    scope = "user" if user else "project"
    match = re.search(r"Loaded \d+ unique skills .*?" + scope + r": (\d+)", log.read_text())
    if not match:
        raise RuntimeError("No skill count in Claude debug log")
    return int(match[1])


def trial(host, folder, installed, user):
    with tempfile.TemporaryDirectory() as tmp:
        app = Path(tmp).resolve() / "app"
        app.mkdir()
        subprocess.run(["git", "init", "-q"], cwd=app, check=True)
        archive = subprocess.check_output(
            ["git", "archive", "01555d7:Samples/LoginSample"], cwd=ROOT)
        subprocess.run(["tar", "xf", "-"], cwd=app, input=archive, check=True)
        home = app.parent / "home"
        (home / ".codex").mkdir(parents=True)
        if installed and user:
            env = dict(os.environ, HOME=str(home))
            env.pop("CLAUDE_CONFIG_DIR", None)
            subprocess.run([sys.executable, ROOT / "install.py"], env=env, cwd=app, check=True)
        elif installed:
            for skill in SKILLS:
                shutil.copytree(ROOT / "skills" / skill, app / folder / "skills" / skill)
        start = time.monotonic()
        count = host(app, user)
        print(host.__name__, installed, count, round(time.monotonic() - start, 3), flush=True)
        if count != (3 if installed else 0):
            raise RuntimeError("Unexpected discovery count")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--user", action="store_true", help="Test install.py in temporary homes")
    args = parser.parse_args()
    for probe, directory in [(codex, ".agents"), (claude, ".claude")]:
        for enabled in [False, True]:
            trial(probe, directory, enabled, args.user)
