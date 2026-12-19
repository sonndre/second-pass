"""Install this toolkit in one existing project. No global registration."""

import argparse
from pathlib import Path
import re

SOURCE = Path(__file__).resolve().parent / "skills"
VERSION = (SOURCE.parent / "VERSION").read_text(encoding="utf-8").strip()
CLIENT_DIRS = {"codex": ".agents", "claude": ".claude"}
CLIENTS = (*CLIENT_DIRS, "both")


def packages():
    coordinator = SOURCE / "workflow" / "SKILL.md"
    if not coordinator.is_file():
        raise SystemExit("Missing workflow skill. Extract the complete Second Pass folder first.")
    routes = re.findall(r"\]\(\.\./([a-z0-9-]+)/SKILL\.md\)", coordinator.read_text(encoding="utf-8"))
    entries = sorted(SOURCE.glob("*/SKILL.md"))
    missing = sorted(set(routes) - {entry.parent.name for entry in entries})
    if not routes or missing:
        raise SystemExit("Incomplete workflow. Check the skill sources: " + ", ".join(missing))
    return entries


def files(folder):
    return {
        path.relative_to(folder): path.read_bytes()
        for path in folder.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }


def claude_files(source, names):
    # Project commands must not shadow Claude's bundled /verify or /simplify.
    result = files(source)
    result.pop(Path("agents/openai.yaml"), None)
    for path, data in result.items():
        if path.suffix != ".md":
            continue
        text = data.decode("utf-8")
        if path.name == "SKILL.md":
            text = text.replace(f"name: {source.name}", f"name: sp-{source.name}", 1)
        if source.name == "workflow":
            for name in names:
                text = text.replace(f"../{name}/", f"../sp-{name}/")
                text = text.replace(f"`{name}`", f"`/sp-{name}`")
        result[path] = text.encode("utf-8")
    return result


def comparable(contents):
    # Git checkouts and ZIP installations can differ only in line endings.
    return {
        path: data.replace(b"\r\n", b"\n") if path.suffix in {".md", ".py", ".yaml"} else data
        for path, data in contents.items()
    }


def install(project, *, check=False, client="codex", case=None):
    project = project.resolve()
    if not project.is_dir() or project.is_relative_to(SOURCE):
        raise SystemExit("Choose an existing project outside the skill sources.")

    sources = [entry.parent for entry in packages()]
    names = [source.name for source in sources]
    pending = []
    conflicts = []
    # Both clients can discover a shared directory even during a single-client install.
    destinations = {host: project / folder / "skills" for host, folder in CLIENT_DIRS.items()}
    if destinations["codex"].resolve() == destinations["claude"].resolve():
        raise SystemExit("Codex and Claude Code need separate skills directories.")

    for host in destinations if client == "both" else (client,):
        claude = host == "claude"
        dest = destinations[host]
        base = dest.parent
        for folder in (base, dest):
            if (folder.exists() or folder.is_symlink()) and not folder.is_dir():
                raise SystemExit(f"Expected a directory at {folder.relative_to(project)}.")
        if not dest.resolve().is_relative_to(project):
            raise SystemExit("The skills directory points outside this project.")
        for source in sources:
            if case and case not in ("workflow", source.name):
                continue
            name = ("sp-" if claude else "") + source.name
            target = dest / name
            if claude and (base / "commands" / f"{name}.md").exists():
                conflicts.append(f".claude/commands/{name}.md")
                continue
            if target.is_symlink() or not target.resolve().is_relative_to(project):
                conflicts.append(name)
                continue
            expected = claude_files(source, names) if claude else files(source)
            if not target.exists():
                pending.append((target, expected))
            elif not target.is_dir() or comparable(expected) != comparable(files(target)):
                conflicts.append(name)

    if check:
        if pending:
            print("Missing: " + ", ".join(target.name for target, _ in pending))
        if conflicts:
            print("Different or unsafe: " + ", ".join(conflicts))
        if pending or conflicts:
            raise SystemExit(1)
        print(f"Project skills match Second Pass {VERSION}.")
        return

    # Check both destinations before writing either of them.
    if conflicts:
        raise SystemExit("No changes made. Review existing skills: " + ", ".join(conflicts))
    for target, contents in pending:
        target.mkdir(parents=True)
        for path, data in contents.items():
            destination = target / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            with destination.open("xb") as stream:
                stream.write(data)
    print(f"Added {len(pending)} project skills.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=f"Second Pass {VERSION}")
    parser.add_argument("--check", action="store_true", help="report missing or differing skills without writing")
    parser.add_argument("--client", choices=CLIENTS, default="codex", help="project client (default: codex)")
    parser.add_argument("project", type=Path, help="existing project directory")
    args = parser.parse_args()
    install(args.project, check=args.check, client=args.client)
