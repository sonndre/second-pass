---
name: decision-log
description: Record consequential engineering choices with rationale, alternatives and evidence in a local decision log. Use for requested handoffs, decision histories or an agreed project logging convention. Skip routine progress updates and speculative lessons.
---

# Leave a decision someone can revisit

Keep a choice if reversing it would change an interface, assumption, result, cost or substantial work. Exclude routine commands, transient errors and personal details. Distinguish a proposal, an accepted choice and an outcome confirmed by a check.

Read the existing log and the supplied evidence. Preserve the project's format and named destination. When asked to create a local log without a specified path, use `docs/decisions.md`. For an advisory request, return the entry in chat. If invoked as part of a longer task without permission to write a record, summarize material decisions in the final handoff.

## Record the choice

Use one short entry per distinct decision. State the chosen action, the constraint that decided it, the meaningful alternative and its trade-off when known. Link to the test, measurement, requirement or source. Say what observation would justify reconsidering the choice. A missing reason or date stays unknown.

Record public engineering rationale only. Exclude credentials, private conversations, raw transcripts and internal deliberations. Describe sensitive evidence at the minimum useful level.

## Maintain the record

Check for the same choice before writing. Repeating the request on unchanged evidence should create no new entry. Preserve the history of accepted decisions. If a later decision replaces one, link the two and identify which is current. Keep uncertain conflicts open until the evidence resolves them.

Reopen the result, verify local references and check that unrelated notes are untouched. If no consequential decision is supported, leave the log alone and explain why.
