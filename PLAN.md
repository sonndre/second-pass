# Second Pass build record

The first seven [skill briefs](design/skill-briefs.md) grew into 13 standalone specialists and a coordinator. The [quick start](README.md#try-it-locally) creates a disposable Git project. The source stays separate from the copies a coding agent uses.

## What shipped

| Stage | Decision | Evidence |
|---|---|---|
| Research | Study real skills and test the ideas against existing projects before adding instructions. | [Handbook](README.md#engineering-skills-handbook) and [source record](handbook/sources.md) |
| First three skills | Start with `quant-check`, `verify` and `deslop`. Use real numerical and service examples alongside a small practice diff. | [Pilot record](pilot/RESULTS.md) |
| Four further skills | Separate diagnosis, design, independent review and preventing recurrence into `investigate`, `simplify`, `interrogate` and `learn`. | [Seven paired exercises](pilot/COMPARISON.md) |
| Local use | Make each procedure usable by itself. For a comparison, run setup twice, once per folder. | [Sandbox creator](pilot/create_sandbox.py) and [integration tests](tests/test_sandbox.py) |
| Second version | Add coordination, four playbooks, interface design and downstream review, performance checks, writing, decision logging and a Markdown knowledge base. Extend quantitative checks and test how the procedures work together. | [Local trials and evidence](pilot/V2.md) |
| Release preparation | Add a replay from the winter sales data, a read-only installation check and CI across operating systems. | [2.1 changes](CHANGELOG.md) and [NO3 review](pilot/NO3.md) |
| Claude Code | Use the same skill sources for two clients. Prefix project commands to preserve Claude Code’s built-in commands. | [Discovery checks](handbook/04-portability.md#claude-code-discovery) and [client tests](tests/test_clients.py) |

## Engineering decisions

| Finding from the handbook | Design decision | What would change the decision |
|---|---|---|
| [A valid ledger can support a wrong caption](handbook/06-portfolio-cases.md) | Build the quantitative check first. Use an independent computation and a named baseline. | If a repository test covers the whole decision, ship that test in its owning project and shrink the skill. |
| [A successful process can yield incomplete evidence](handbook/03-engineering-examples.md) | Make verification report the actual behavior covered and any missing checks. | If the project’s existing report already does this, point to it directly. |
| [pstack separates cleanup from defect hunting](handbook/02-poteto.md) | Give cleanup a small scope and allow a justified no-change result. | If it misses real redundancies or causes regressions, limit it to advice while revising. |
| [Discovery differs across clients](handbook/04-portability.md) | Keep procedures in ordinary Markdown. Start with Codex and local tools. | Add a host-specific component only after observing a specific incompatibility. |
| [Skill selection and effectiveness are separate](handbook/05-evaluation.md) | Test explicit invocation and everyday requests independently. | If the procedure helps only when explicitly named, improve the name or keep using it directly. |

## What changed after review

- **Setup.** The pilot exposed writes to an inherited Git index. Child Git processes now clear inherited repository paths. A later Windows trial created a complete project but failed while printing a path containing `✓` to a legacy console. Setup now prints a plain success message. Both cases have regression tests.
- **Calculation.** One set per series tracks the dates already seen. Immediately rejecting duplicate dates lets the final count prove complete coverage inside the bounded window. A malformed CSV row outside the comparison still fails structural validation. The [skill](skills/quant-check/SKILL.md) and [tests](tests/test_paired_totals.py) make that boundary explicit.
- **Verification.** A failed pickup and a neighboring record surviving were insufficient to prove a successful pickup. The [replay](pilot/COMPARISON.md#a-miss-that-changed-the-skill) led to a more specific control and a fresh trial.
- **Scope.** The sandbox derives its choices from the exercise folders. A test checks that they match the installed packages. The requested coordinator runs selected procedures for continuing work. Its exercise gets the whole suite while specialist exercises remain isolated.

## Evidence still needed

The trials used explicit instructions to load a skill. For routine use, note which decisions changed, any unnecessary work and the cost of a second reviewer. Use [the worksheet](handbook/07-worksheet.md) for a new task before seeing the answer. Retire an instruction when a reliable project check covers it.
