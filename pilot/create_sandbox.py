"""Create a new offline practice project. Requires Python 3.10+ and Git."""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = HERE / "cases"
sys.path.insert(0, str(HERE.parent))
from install import CLIENTS, SOURCE, install


def create(target, *, baseline=False, case=None, client="codex"):
    target = target.resolve()
    if any(target.is_relative_to(folder.resolve()) for folder in (SOURCE, CASES)):
        raise SystemExit("Choose a directory outside the skill and case sources.")
    if not shutil.which("git"):
        raise SystemExit("Git is required to set up the practice diff.")
    if target.exists():
        raise SystemExit(f"Choose a new directory. Already exists: {target}")
    # A caller running inside a Git hook can pass its own repository and index.
    env = os.environ.copy()
    for key in (
        "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
        "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_IMPLICIT_WORK_TREE",
    ):
        env.pop(key, None)
    target.mkdir(parents=True)
    subprocess.run(["git", "init", "--quiet", "--template="], check=True, cwd=target, env=env)
    if case:
        for artifact in (CASES / case).iterdir():
            if artifact.is_file():
                shutil.copyfile(artifact, target / artifact.name)
        if case == "deslop":
            subprocess.run(
                ["git", "add", "-N", "-f", "--", "allocation.py"], cwd=target, env=env, check=True
            )
    else:
        prepare_demo(target, env)

    if not baseline:
        install(target, client=client, case=case)
    print("Practice project ready.")


def prepare_demo(target, env):
    for filename in ("report.md", "settlements.csv", "test_routing.py"):
        shutil.copyfile(HERE / "fixtures" / filename, target / filename)

    # Use the index as the original. No commit or Git identity is needed.
    source = target / "routing.py"
    source.write_bytes(b'"""Small intake rules for a municipal purchasing queue."""\n')
    note = target / "notes.txt"
    note.write_bytes(b"Personal notes\n")
    subprocess.run(
        ["git", "-c", "core.autocrlf=false", "add", "-f", "--", "routing.py", "notes.txt"],
        cwd=target, env=env, check=True,
    )
    shutil.copyfile(HERE / "fixtures" / "routing.py", source)
    note.write_bytes(b"Personal notes\nCheck next week's budget.\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="new project directory")
    cases = sorted(p.parent.name for p in CASES.glob("*/request.txt"))
    parser.add_argument("--case", choices=cases, help="prepare one task with its skill and dependencies")
    parser.add_argument("--baseline", action="store_true", help="omit all local skill copies")
    parser.add_argument("--client", choices=CLIENTS, default="codex", help="project client (default: codex)")
    args = parser.parse_args()
    create(args.target, baseline=args.baseline, case=args.case, client=args.client)
