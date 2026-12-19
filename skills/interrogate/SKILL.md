---
name: interrogate
description: Independently challenge a proposed change, reproduce defects and reject unsupported review findings. Use for adversarial review or a consequential assumption that needs an independent check. Skip routine cleanup and straightforward test runs.
---

# Challenge a change

Review the requested behavior and patch. Keep review separate from repair. Leave files and staging intact unless the request includes an edit.

## Give each reviewer a fair test

Freeze the requirement, base, candidate and relevant inputs. Include unstaged or new files that affect execution. A clean checkout alone can silently drop the change under review.

When independent review is available and permitted, give a fresh reviewer the same candidate and a neutral brief. Share the contract, permitted tools and a bounded task. Withhold your diagnosis, proposed fix and other reviewers’ answers. Use separate scratch state for any writes. Keep the lead's own investigation independent until comparison.

If independent review is unavailable, run a second test using a different method and label it a self-check. State the limitation. Do not imply multiple models or reviewers participated.

## Try to disprove each finding

- Ask which valid input would violate the contract. Produce a small failing example and a nearby passing case. For a claimed regression, compare the same input on the base if available.
- Replay the strongest reproduction against the intended revision. Confirm the expectation from a requirement or existing caller. Look for a supported exception that makes the behavior intentional.
- A missing dependency, an invalid fixture or a disagreement about style warrants no defect claim. Keep unresolved risks separate. Combine findings with the same cause.

Lead with confirmed findings in order of consequence. For each, give the affected location, input or command, expected and observed behavior, and impact. Identify who reproduced what. If no defect survives, say which paths were checked and what remains untested. Avoid a blanket approval.
