# Second Pass releases

## 2.2.1

- Fixed [a shared-directory bug](pilot/INSTALLER.md) in single-client installs and checks. Both paths now have to resolve to distinct directories, even when only one client is selected.
- Added the [MIT license](LICENSE), documented the hydropower data source and clarified which client tests involved a model.

The skills are unchanged from 2.2.0. To check an existing installation, run `python -B install.py "../my project" --client both --check` from the new toolkit. For one client, use `--client codex` or `--client claude`.

If the directories are linked, back up the shared contents and any local edits first. Give each client its own directory, checking for links on the parent folders too. Keep Codex copies in `.agents/skills` and Claude Code’s `sp-` copies in `.claude/skills`. Inspect both directories for leftover copies before rerunning the check. Once the paths are separate, `--check` ignores extra skill folders. The installer never deletes existing copies.

## 2.2.0

- Added Claude Code support for all 14 skills. Choose a [local project install or a plugin session](README.md#try-it-locally).
- The installer, read-only check and practice project now accept `--client codex`, `--client claude` and `--client both`. Codex remains the default.
- Added [integration tests](tests/test_clients.py) for the coordinator’s links, the calculation helper and conflicts in either client’s files.

Existing 2.1 Codex skills are unchanged. To add Claude Code alongside them, run `python -B install.py "../my project" --client both` from this version. Matching Codex copies stay in place. Run the same command with `--check` to verify both sets.

## 2.1.0

- Added a [winter hydropower replay](examples/hydropower/README.md) and checked the packaged workflow on a [second hydropower study](pilot/NO3.md).
- Added automated package, routing and local link checks. [GitHub Actions](.github/workflows/checks.yml) is configured for pull requests and pushes.
- Added `python -B install.py --version` and `python -B install.py --check "../my project"`. The latter reports which skills are missing or different and exits with status 1 if the installed folders need attention. It writes nothing.

The skill contents are unchanged from 2.0. To check a 2.0 installation, run the **new** installer with `--check`. If the copies match, no reinstall is required. The version comes from the [toolkit](VERSION). The comparison ignores Windows versus Unix line endings in Markdown, Python and YAML without rewriting the installed files. It also checks that the coordinator's specialist folders are present in the download.

For an older or customized installation, compare any differing folders with the package in `skills/`. Preserve your changes before moving a conflicting copy outside the discovery directory. Rerun `python -B install.py "../my project"` to add missing packages. A conflict stops the install before copying. The installer never deletes old skills or registers them globally.

## 2.0

Added the coordinator, four playbooks, six specialists and the local installer. See the [trial record](pilot/V2.md).

## 1.0

Seven independent procedures with [paired exercises](pilot/COMPARISON.md).
