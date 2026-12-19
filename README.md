# Second Pass

I use Second Pass to review code and check the numbers in my personal projects. It includes 14 skills for Codex and Claude Code.

I kept finding edge cases that AI assistants had missed in [my two previous projects](#where-the-checks-came-from). While building [Norwegian Hydropower](https://github.com/sonndre/norwegian-hydropower), I developed the workflow behind Second Pass to catch those mistakes earlier. For the NO5 backtest, I asked Codex to lock in the strategies before the run and verify the results at each step.

## One word changes the result

In a separate [winter study in NO3](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/results/winter/summary.md#L5-L21), the Scenario strategy earned 4,506.60 NOK less than Mean. What if I change **Mean** to **Fixed** and leave the number alone? The original ledger checks still pass because they never read that sentence.

Try it from the repository root with Python 3.10 or newer. The [example](examples/hydropower/README.md) includes 98 days of simulated sales from the project and runs offline.

```sh
python -B examples/hydropower/replay.py
```

```text
PASS     Published claim    Scenario earned 4,506.60 NOK less than Mean.
CAUGHT   Relabeled claim    Scenario earned 4,506.60 NOK less than Fixed.
The ledger shows a shortfall of 11,250.34 NOK against Fixed.
```

The published report was correct. The replay deliberately changes one label and checks both comparisons against the daily figures. It tests those two claims without rerunning the simulator.

## Where the checks came from

- **[Procurement Signals](https://github.com/sonndre/procurement-signals)** once flagged `serveringsvogner` (serving carts) as server infrastructure. When cleaning up code, I want to know which input needs an odd-looking exception. In this case `serverdrift` still has to match.
- **[NTNU Study AI Bridge](https://github.com/sonndre/ntnu-study-ai-bridge)** could show 25 of 26 updates and then return an empty second page. Testing the first page missed the bug. The check now follows the saved position across requests.

Both issues were fixed in their own repositories. The [case notes](handbook/06-portfolio-cases.md) show the earlier behavior, fixes and controls. These examples shaped how I ask for cleanup and verification.

## Try it locally

From the Second Pass directory, choose one command. Replace `../my project` with an existing project directory. The installer needs Python 3.10 or newer.

| Client | Install in the project | Start a task |
|---|---|---|
| Claude Code | `python -B install.py "../my project" --client claude` | `/sp-workflow` |
| Codex | `python -B install.py "../my project"` | `$workflow` |
| Both | `python -B install.py "../my project" --client both` | Use the command for the current client |

Open a fresh session in that project. Let the coordinator choose checks or call a specialist directly.

```text
/sp-workflow Fix the missing second page. Reproduce it first, then verify both pages.
/sp-quant-check Check the benchmark, units and information available at each decision.
/sp-bible Turn the project notes into a linked Markdown handbook. Keep unresolved questions visible.
```

Codex reads `.agents/skills/` and uses `$workflow`, `$quant-check` and `$bible`. Claude Code reads `.claude/skills/`. The `sp-` prefix keeps [Claude’s own commands](https://code.claude.com/docs/en/skills#resolve-skills-that-share-a-name) available, including `/verify` and `/simplify`.

Keep the two skills directories separate, even if you install one client at a time. The installer skips identical copies and stops on conflicts. Append `--check` to compare the chosen installation without writing files. [Upgrade notes](CHANGELOG.md)

**For a single Claude Code session**, you can skip the installer. From your project, point `claude --plugin-dir "../second-pass-2.2.1"` at the extracted folder containing [the plugin manifest](.claude-plugin/plugin.json). Use `/second-pass:workflow` or `/second-pass:quant-check`. Choose one Claude setup per project to avoid duplicate entries.

**For a disposable trial**, run `python -B pilot/create_sandbox.py ../practice --client both` from Second Pass with Git installed. In the new project, try `/sp-workflow Check report.md against settlements.csv without editing either file.` The fixtures use synthetic data. The Python checks run offline. Agent sessions require a configured client.

## Pick a skill

The table uses Codex names. For example, `$deslop` becomes `/sp-deslop` in a Claude project install or `/second-pass:deslop` in a plugin session.

[**$workflow**](skills/workflow/SKILL.md) selects a playbook for [repair](skills/workflow/references/repair.md), [building](skills/workflow/references/build.md), [review](skills/workflow/references/review.md) or [auditing a claim](skills/workflow/references/claim.md). It can skip the specialists for a trivial edit. Ask it to continue throughout a conversation and invoke it again in new sessions.

| Task | Specialists |
|---|---|
| Choose the scope and design | [`$simplify`](skills/simplify/SKILL.md) · [`$architect`](skills/architect/SKILL.md) |
| Diagnose a failure and check downstream effects | [`$investigate`](skills/investigate/SKILL.md) · [`$blast-radius`](skills/blast-radius/SKILL.md) |
| Exercise the behavior or challenge a proposed change | [`$verify`](skills/verify/SKILL.md) · [`$interrogate`](skills/interrogate/SKILL.md) |
| Audit numerical results or compare performance | [`$quant-check`](skills/quant-check/SKILL.md) · [`$benchmark`](skills/benchmark/SKILL.md) |
| Clean up code or edit prose | [`$deslop`](skills/deslop/SKILL.md) · [`$unslop`](skills/unslop/SKILL.md) |
| Record a decision, prevent a repeat or build a reference | [`$decision-log`](skills/decision-log/SKILL.md) · [`$learn`](skills/learn/SKILL.md) · [`$bible`](skills/bible/SKILL.md) |

## What I checked

An independent review caught a partial installation while I was adding Claude Code support. Later, I found a way to put 28 skills in one directory and still pass both clients’ checks. [Here’s how I reproduced and fixed both failures](pilot/INSTALLER.md).

I used the packaged workflow to [review a second NO3 study](pilot/NO3.md). Scenario beat Shuffled by 5,154.74 NOK, but Fixed beat Scenario by 16,168.40 NOK. I can defend the gain against Shuffled. I can't recommend Scenario for production on that evidence.

An ordinary Codex review reached the same conclusion. In [seven earlier paired exercises](pilot/COMPARISON.md), both approaches also got all seven main decisions right. These trials give me repeatable checks. They don't establish a general improvement in accuracy or speed.

```sh
python -B -S -m unittest discover -s tests -v
```

The [GitHub Actions workflow](.github/workflows/checks.yml) is configured to run the suite, winter replay and practice tests on Windows and Linux with Python 3.10 and 3.14. I used Codex for the [agent trials](pilot/V2.md). With Claude Code I checked installation and [command discovery](handbook/04-portability.md#claude-code-discovery). I haven’t run a task with a signed-in Claude model.

## Engineering skills handbook

I used Codex to develop the skills, write and run tests, and draft the documentation. Lauren Tan’s [pstack](https://github.com/cursor/plugins/tree/main/pstack) influenced the coordinator and the emphasis on proving a claim with a working example. The toolkit runs without Cursor.

[Design notes](handbook/01-design.md) · [Study of pstack](handbook/02-poteto.md) · [Evaluation methods](handbook/05-evaluation.md) · [Example knowledge base](pilot/rainboard/index.md) · [Build record](PLAN.md) · [Sources](handbook/sources.md)

## License

The [MIT license](LICENSE) covers the original work in Second Pass. The [hydropower example](examples/hydropower/README.md#source-and-limits) includes simulated sales and credits the source of the electricity prices used in the original study.
