# Diagnose and repair

1. Run `investigate` on the reported interface. Keep the smallest input that fails, a nearby success, and the first incorrect state. For diagnosis only, stop with that evidence.
2. For an authorized repair, turn the observation into a failing check where feasible. Check that it fails for the reported reason. If the failure cannot be reproduced, identify what remains uncertain before editing.
3. Fix the point that created the wrong state. If the contract changes outside the edited module, use `blast-radius` on the affected consumer.
4. Run `verify` on the same input and the control. Read the final diff and check the change left other work intact. If this pattern has recurred, use `learn` to identify a lasting check. Avoid duplicating a check you just added.
