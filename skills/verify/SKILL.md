---
name: verify
description: Reproduce a reported failure, confirm a fix or exercise a stated behavior on a specific build. Use when the user needs execution evidence or coverage gaps. Skip source-only explanations, copy editing and standalone numerical audits.
---

# Verify a behavior

Start from what the user should be able to observe. Choose the smallest check that would fail if that claim were false. Verification alone leaves product code and user data unchanged.

## Establish the target

Identify the candidate revision, running instance or artifact. Confirm that it contains the change. If you cannot establish which build is running, qualify the result. Pin the relevant input and settings, including defaults. Prefer isolated state and synthetic inputs for stateful operations. Respect the requested interface and side-effect limits.

## Exercise the discriminating path

- When comparing revisions, replay the same steps on both. Record the old failure and the candidate outcome. If only the candidate exists, report what works now and leave the historical cause open.
- Follow the transition that carries the risk. For pagination, track item identities and saved position across page boundaries. For persistence, reopen from a fresh session. For cancellation, check what state remains after the operation stops. Choose the case that matches the request.
- Pair a failure with a nearby success. For a selective operation, run it once with distinct targets and once with easily confused targets. Check both the intended change and what must survive. A passing alternate configuration does not establish behavior under the default.
- Check that the intended tests were selected, executed and asserted the relevant outcome. Inspect counts, skips, errors and structured results alongside the exit status. If nothing ran, fix the selection and retry within scope. If the request is to assess a supplied run, keep that run's verdict distinct from any new run.

## Check the test itself

For new tests or a disputed safety check, ask which observable mistake the assertion would catch. Derive the expected result from the contract. If useful, demonstrate on an isolated copy that a wrong output fails and a harmless internal change passes. Never inject faults into a live environment. A historical failure on the old code can supply the negative case.

## State exactly what is established

Report each material claim as **confirmed**, **contradicted** or **unverified**. Give the target, command or interaction, expected behavior and observed result. Separate observations outside the stated input domain from contract failures. An installation error, missing input or empty run leaves the claim unverified.

Identify the highest interface actually exercised. A service call establishes service behavior. A browser journey, transport or external integration requires its own evidence. Do not infer the cause of a failure from an unrelated failing command. If fixing was requested, repeat the original reproduction after the edit and report remaining gaps.
