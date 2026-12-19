# How a second install put 28 skills in one folder

I wanted to add Claude Code support without changing anyone’s Codex setup. Codex should find 14 skills under `.agents/skills`. Claude Code should find 14 prefixed skills under `.claude/skills`. I used the [repair playbook](../skills/workflow/references/repair.md) to check whether the installer kept those two sets separate.

## The first failure

During development of 2.2.0, an independent review found a way to leave a project half installed. Create an ordinary file named `.claude`, then ask for both clients. The installer copied the Codex skills before it discovered that it couldn’t create a directory at `.claude`.

The fix was to check both destination paths before copying the first skill. The [regression test](../tests/test_clients.py) also covers a file at `.claude/skills`, a conflicting command and locally edited skills. Each conflict must leave the original files alone.

## The case that still passed

The combined command also rejected two directories pointing to the same location. I missed a simpler way to reach the same state. Install Codex, link the Claude skills directory to the Codex one, then install Claude Code separately.

In 2.2.0 the installer only compared paths it had seen **during that command**. With one client selected, there was nothing to compare. Both individual `--check` calls passed because each found its own 14 skills in the shared folder.

I replayed both installation orders in temporary projects. The counts below are `SKILL.md` files on disk after the second command.

| Setup | 2.2.0 | 2.2.1 |
|---|---|---|
| Separate directories | 14 in each | 14 in each |
| Shared directory | 28 together, exit 0 | Original 14 unchanged, exit 1 |

The [installer](../install.py) now resolves both paths before it chooses which client to update. That catches a link between the parent directories even before either `skills` folder exists.

`--check` rejects a shared path. Once the paths are separate, it checks only the expected skills for the selected client. I tried splitting a mixed installation and leaving all 28 entries in the Codex folder. The check passed after I installed Claude Code’s 14 skills in their own folder. That’s why the [upgrade notes](../CHANGELOG.md) include a manual check for leftover copies.

## Repeat the checks

From the toolkit root, run this with Python 3.10 or newer.

```sh
python -B -S -m unittest discover -s tests -p test_clients.py -v
```

The tests use temporary projects. Look for `test_both_clients_preflight_before_copying_anything` and `test_separate_installs_reject_a_shared_directory`. If the system disallows directory symlinks, the link tests report a skip. A skipped test leaves that case unverified.
