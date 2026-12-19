# Writing skills that work outside Cursor

The portable part is a decision procedure a capable agent can follow using ordinary tools. The host decides how to discover it, which tools exist and what actions are permitted. A Markdown instruction cannot grant permissions or make a missing tool appear.

## The smallest useful package

The [Agent Skills specification](https://agentskills.io/specification) requires a folder and a file named `SKILL.md`. The file starts with YAML frontmatter. The following is an illustrative fragment for a future skill.

```markdown
---
name: quant-check
description: Check a numerical claim against underlying data, including its unit, period and benchmark. Use for reports, simulations and chart comparisons.
---

Identify the claim as displayed. Recompute it from the closest available
independent inputs. Name the comparison and unit. If the source is missing,
say which part of the claim remains unverified.
```

The directory name must match `name`. Use 1–64 lowercase letters, digits or hyphens, with no leading, trailing or doubled hyphens. The description is required and can contain up to 1,024 characters. The standard recommends a short entry point and a body below 500 lines. Treat that as an upper guide. The fragment above already contains the central decision.

| Where information lives | When it is useful | Example |
|---|---|---|
| Name and description | During selection, subject to the host’s discovery behavior | Distinguish a numerical audit from general code review. |
| Body | Each time the skill runs | Require an independently derived comparison and identify missing inputs. |
| `references/` | Only for the applicable variant | How to detect forecast leakage from issue and delivery timestamps. |
| `scripts/` | When execution is repeatable and worth maintaining | Reconcile two ledgers using integer units. |
| `assets/` | When a deliverable needs a reusable input | A report template, if users really need consistent formatting. |

Keep file references relative to the skill folder. Use a short, direct link at the decision where a reference is needed. Before relying on a helper, test it from a different working directory, including a path with spaces. Resolve tool resources from the skill location and repository inputs from the requested project. Mixing those roots can silently test the wrong checkout.

## Codex behavior worth testing

[OpenAI’s skill guide](https://learn.chatgpt.com/docs/build-skills) documents project discovery in `.agents/skills` along the path from the working directory to the repository root. In the CLI and IDE, a user can mention a skill with `$`. The name matters even when the description is excellent. The guide says that starting with Codex CLI 0.176.0, the model’s initial list normally omits descriptions. Other clients can differ.

For a future local pilot, place the package in a **disposable test repository** under `.agents/skills/quant-check/SKILL.md`. Confirm it appears in that client. Try a direct request for `$quant-check`, a natural request to check a chart, and a request to change its color. Inspect what loaded if the client exposes it. Record the host and version with the result. Check for a second copy if two indistinguishable entries appear.

Codex supports optional `agents/openai.yaml` metadata and invocation settings. Keep host-specific options outside the shared instructions. Start with the ordinary discovery behavior and test the actual names, especially broad names such as `verify`. The same file format across hosts does not establish equivalent routing.

## Claude Code discovery

The [project installer](../install.py) uses `.claude/skills/sp-workflow/SKILL.md` for `/sp-workflow`. Claude Code already offers `/verify` and `/simplify`. To avoid [name collisions](https://code.claude.com/docs/en/skills#resolve-skills-that-share-a-name), the installer prefixes project skills and updates the coordinator’s links and playbooks. A [local plugin](https://code.claude.com/docs/en/plugins/overview) can use the original folders directly. The [manifest](../.claude-plugin/plugin.json) supplies the `second-pass` namespace.

I checked both layouts with Claude Code 2.1.353 on Windows. In a practice project with both clients installed, the CLI listed all 14 `sp-` commands. In a separate project with the plugin loaded, it listed all 14 `second-pass:` commands. Both lists retained `verify` and `simplify`. These checks read the client's command list without asking a model to solve the task.

To repeat the check, run `claude plugin validate --strict .` from the toolkit root. Then try each [setup](../README.md#try-it-locally) in a separate project. In Claude Code, type `/sp-` or `/second-pass:` and check the suggestions. To test judgment separately, ask the coordinator to audit the practice report and compare its conclusion with the source rows.

## A process can succeed while the result is wrong

Anthropic’s [spreadsheet skill](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/xlsx/SKILL.md) is a useful example even for someone who never edits spreadsheets. Its helper [assigns a status based on formula errors](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/xlsx/scripts/recalc.py#L470-L484). The [command’s exit code](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/xlsx/scripts/recalc.py#L887-L899) distinguishes a failed operation from a returned report. A returned report can still list formula errors.

There are three separate questions here.

1. Did the tool execute against the intended file?
2. Did its report contain an error or omit a required check?
3. Does the calculated value answer the question the reader asked?

A spreadsheet can add the wrong range without producing a formula error. The same distinction appears in the [winter report exercise](06-portfolio-cases.md). A valid sales ledger can support an incorrect caption.

For a new helper, document inputs, units, required programs, side effects, outputs and how to distinguish success, a failed assertion and a blocked run. The [Agent Skills script guide](https://agentskills.io/skill-creation/using-scripts) covers noninteractive execution, helpful diagnostics and machine-readable results. Start with an existing project command when one already answers the question.

## Replace product assumptions with observable behavior

| Assumption in a hosted workflow | Portable behavior when that facility is absent |
|---|---|
| A named slash command exists | Describe which diff to read and what evidence would justify each edit. |
| Every repository uses `main` | Use the requested base or the pull request target. Compare committed work from the merge base with that integration branch. A branch’s tracking upstream may be its own remote copy. State whether staged, unstaged and untracked work is included. Clarify materially ambiguous bases. |
| A second model is available | Run a separate check yourself and label it a self-check. Claim independence only when the reviewer actually worked independently. |
| The application has an automation driver | Use the supported interface you can exercise. Report unobserved transitions as unverified. |
| A missing dependency can always be installed | Identify the missing capability and continue unrelated local checks within the requested scope. |

Review third-party skill files, scripts, external calls and writes before adoption. Reading a public example for design research requires no installation. When testing an unfamiliar workflow, prefer a disposable copy, synthetic data and the minimum permissions that exercise the behavior.

**Further reading** · [How to evaluate those choices](05-evaluation.md) · [Research notes and source boundaries](sources.md)
