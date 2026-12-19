---
name: blast-radius
description: Trace what a change could break downstream, including consumers outside the diff. Use for compatibility checks, changed defaults, exported data and rollout risk. Keep a general search for unrelated defects separate.
---

# Follow the changed behavior

Name the base and candidate. Identify what another component can observe differently. Include relevant uncommitted inputs. Keep the review read-only unless a repair was requested.

## Find the exposed consumer

Follow the changed value across its boundary. Search for the artifact a consumer receives, such as a file path, field name, saved record or event. A consumer may never import the producer. Check who can still see old data or run an older version after rollout.

State what must be true for the most consequential consumer to keep working. Find the code or contract that would settle it. Stop following a path when the difference provably disappears.

## Run the handoff

Give both versions the same input. Pass each actual output to the same consumer in isolated local state. Pick a case where the old and new meanings would yield visibly different results. Check the downstream decision even if both runs exit successfully. Include a nearby unaffected case.

If a deployed consumer is unavailable, test its closest local contract and state the gap. A search with no matches cannot rule out external consumers.

Report the changed boundary, affected consumer and consequence. Give the command or interaction, expected outcome and observation. Separate demonstrated breakage, paths that still work and material unknowns. Recommend the smallest compatible rollout the evidence supports.
