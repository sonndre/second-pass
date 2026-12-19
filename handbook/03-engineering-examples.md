# Engineering skills in practice

Three questions help explain why a skill earns its place. Which decision does it change? What can a script settle reliably? What should the agent say when evidence runs out?

These examples come from source inspection. [Superpowers](https://github.com/obra/superpowers) has substantial public interest and publishes its own test scenarios. OpenAI distributes [plugin examples](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/README.md). Both make useful design references. Neither popularity nor inclusion in a catalog tells us how often a particular skill catches real defects.

## Superpowers makes a hypothesis testable

The [systematic debugging skill](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md#L44-L201) starts with a failure. It asks the agent to locate the point where observed behavior diverges from expected behavior, compare a working case, then test one explanation at a time. Its [companion verification skill](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md#L21-L50) starts at the other end. What would justify telling someone the problem is fixed?

Consider this application to the [NTNU Bridge pagination regression](https://github.com/sonndre/ntnu-study-ai-bridge/blob/ae4824079e78608e57b4383ab4c231cb304a5457/tests/briefing.test.ts#L94-L109). Suppose a reviewer proposes raising the page limit from 25 to 50 so a briefing with 26 changes fits. That might make the complaint disappear. It leaves the behavior at 51 changes unexplained.

| Decision | Useful observation |
|---|---|
| Where should we look? | Compare a briefing that fits on one page with one that needs a second page. Inspect the saved reading position after the first page. |
| Which observation distinguishes the explanations? | If the position already covers every change while one is still unread, investigate when the service marks changes as seen. |
| What would establish a fix? | With the original limit, collect all 26 distinct IDs over two pages. Check when the position advances and confirm the next briefing has no repeats. |

The proposal to raise the limit is hypothetical. The linked test supplies the actual acceptance criteria. A useful `$investigate` can stop after identifying the distinguishing observation when the request only asks for diagnosis. A `$verify` report should disclose whether anyone also reproduced the failure on the earlier revision.

**Where to use less process.** Superpowers specifies an architecture discussion after three failed attempts. Repeated failed fixes are a good reason to reconsider assumptions. Three attempts alone say little about architecture. If three runs all failed because the test fixture was missing, restore the fixture before reconsidering the design.

The authors also publish a [scenario about pressure from senior colleagues](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/tests/systematic-debugging/pressure-scenarios/test-pressure-3.md). It names the preferred process inside the exercise. That makes it useful for testing adherence. To test independent diagnosis, give the reviewer the failing behavior and the code, then withhold the proposed diagnosis and scoring rules.

## OpenAI separates mechanical checks from judgment

OpenAI’s [historical GitHub CI skill](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-fix-ci/SKILL.md) has a narrow scope. It handles GitHub Actions failures on pull requests and reports an external provider’s link when it cannot inspect that system. The [catalog is deprecated](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/README.md). Its implementation remains worth studying.

The [Python helper](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-fix-ci/scripts/inspect_pr_checks.py#L182-L284) adapts to differences in available CLI fields and distinguishes logs that are pending from logs it cannot retrieve. The agent decides whether a log excerpt explains a failure. A repeatable parser and an engineering diagnosis belong in different places.

There is a subtle limit in the [return path](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-fix-ci/scripts/inspect_pr_checks.py#L96-L136). If the helper receives an empty list of checks, the failure list is empty too. It exits successfully. A caller who translates that exit code into “all required tests ran and passed” would overstate the evidence. For `$verify`, record which checks were expected, which ran, and which remain unresolved. An empty run is a useful test case for the verifier itself.

## What a model audit can teach a code reviewer

OpenAI’s [model audit skill](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/public-equity-investing/skills/model-audit-tieout/SKILL.md#L31-L69) separates inspecting a model from rebuilding it. It traces outputs to assumptions and distinguishes formula mistakes from missing evidence. A [related quality checklist](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/public-equity-investing/skills/dcf-model-builder/references/qa-checks.md) distinguishes conditions that invalidate a result from warnings requiring judgment.

For `$quant-check`, try the [hydropower winter table](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/results/winter/summary.md#L5-L19). Recomputing gross sales gives a useful counterexample to checking numbers in isolation.

| Comparison | Recomputed difference in NOK |
|---|---:|
| Scenario minus Mean | 2,725,437.28 − 2,729,943.88 = −4,506.60 |
| Scenario minus Fixed | 2,725,437.28 − 2,736,687.62 = −11,250.34 |

Both amounts appear in the report. A chart can display a real number and still attach it to the wrong comparison. Check the selected policies, dates, unit and subtraction order together. A swapped benchmark is a demonstrable error. Whether the same policy would perform well next winter remains an open question.

For a short review, the useful output is the disputed claim, the source rows, the calculation and the consequence. The audit skill’s extensive workbook presentation requirements can stay with the workbook.
