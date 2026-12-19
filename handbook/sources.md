# Research record

Reviewed 19 December 2026. The chapters contain the file and line links. This page explains how the examples were selected and how much weight to give each one.

## Why these examples

I selected examples that make different decisions visible. Practitioner testimony, distribution, visible adoption, published tests and a controlled performance comparison answer different questions. There is no reliable public ranking of how much each of these skills improves a real patch.

| Source family | Evidence available | Why study it | Important limit |
|---|---|---|---|
| [Lauren Tan’s pstack](https://github.com/cursor/plugins/tree/37a77f767cd0a409a746e00bff005f6a9166d218/pstack) and [Cursor Team Kit](https://github.com/cursor/plugins/tree/37a77f767cd0a409a746e00bff005f6a9166d218/cursor-team-kit) | Stated daily use, public instructions and [talk summary](https://ai.engineer/code/2026/talks/lauren-tan) | How one engineering team divides judgment, automated checks and orchestration | Cursor’s tool names and model choices depend on its environment. |
| [Tan’s verification example](https://github.com/poteto/verification-skill-example/tree/d5abe70d0d8c671672b6cef4069363f26c488feb) | Feature references and cross-feature journeys | How to ask for direct runtime evidence | Atlas is illustrative and lacks the actual driver. |
| [Superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | Source, pressure scenarios and public install counts | Distinguishing a cause from a plausible explanation and testing compliance under pressure | Passing a scenario that names the right procedure is weaker evidence of independent diagnosis. |
| [OpenAI’s historical catalog](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431) and [plugin examples](https://github.com/openai/plugins/tree/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4) | Distributed examples, including executable helpers and audit references | Separating tool output from judgment and documenting the boundaries of a review | The older catalog is deprecated. Treat that snapshot as a source study. |
| [Anthropic’s skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills) | Skill-creator evaluation procedures and a spreadsheet helper with structured results | How to compare variants and interpret a successful process that found errors | The implementation depends on its host and installed programs. |

## Sources to revisit as the toolkit evolves

| Question | First reference | When to revisit |
|---|---|---|
| Which fields are portable? | [Agent Skills specification](https://agentskills.io/specification) and [script guidance](https://agentskills.io/skill-creation/using-scripts) | Before adding a new file convention or platform dependency. |
| How much detail belongs in a skill? | [Authoring practices](https://agentskills.io/skill-creation/best-practices) | When instructions grow after a failure. |
| How does the client actually select it? | [OpenAI’s skill guide](https://learn.chatgpt.com/docs/build-skills), [Claude Code skills](https://code.claude.com/docs/en/skills) and [plugin manifests](https://code.claude.com/docs/en/plugins/manifest-reference) | When the client changes, a name collides or activation looks unreliable. |
| How can we test selection separately from output? | [Trigger evaluation](https://agentskills.io/skill-creation/optimizing-descriptions), [output evaluation](https://agentskills.io/skill-creation/evaluating-skills) and [OpenAI’s walkthrough](https://developers.openai.com/blog/eval-skills) | Before comparing versions or reporting results. |
| How large might the effect be? | [SkillsBench v4](https://arxiv.org/abs/2602.12670v4) and [Evaluating AGENTS.md v3](https://arxiv.org/abs/2602.11988v3) | When designing a comparison. They study different interventions. |

## Scope and provenance

The research used the public sources above, the local Codex skill-authoring guide, project regression notes and small isolated checks described in [the case chapter](06-portfolio-cases.md). Public repositories were read as design examples. Their installation commands and agent instructions were not executed as part of this study.

The sample is deliberately selective. No third-party skill was performance-tested here. Published results describe their authors’ experiments. Subsequent [paired exercises](../pilot/COMPARISON.md) and the [NO3 audit](../pilot/NO3.md) found agreement on the main decisions in both conditions. The [version 2 trials](../pilot/V2.md) tested functionality separately. Before reusing upstream code or text, inspect the relevant license at the selected revision and preserve any required attribution. Prefer original instructions based on observed decisions.
