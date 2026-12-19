# Can the reported result be reproduced and used?

## Replay one run

Record the revision, input version, time window, configuration, model and solver versions, initial state, random seed or draws, termination status and command. Run in isolated output directories. Compare the same configuration twice before perturbing it. Locate the first differing period or decision if matching totals conceal different paths.

Check solver status, tolerances and reported optimality gap. A feasible incumbent at a time limit supports an achieved value. Claiming optimality requires a bound or other evidence. A replay of the same implementation establishes repeatability. Use a separate balance or small worked example for correctness.

## Test the binding constraints

- **Units.** Trace one interval by hand. At 8 MW for 15 minutes, production is 2 MWh. At 500 NOK/MWh the gross revenue is 1,000 NOK. Check interval length, missing hours, clock changes, sign and currency scale before summing.
- **Conservation.** In a water ledger, opening volume plus inflow minus release, spill and other losses must match closing volume. Use consistent volume units. Converting water volume to energy requires the model's conversion assumptions. Check continuity across periods and actual capacity, release, ramp and nonnegativity limits where applicable.
- **Economics.** Rebuild revenue and subtract the costs stated in the objective. Check equal starting resources and ending obligations. Extra sales funded by emptying storage can reverse the ranking once remaining inventory is valued. Report gross sales and net value separately.

## Find the decision boundary

Name the uncertain assumption most capable of changing the decision. Set a defensible range before looking for a favorable result. Hold other inputs and random draws fixed, vary the assumption across that range and report where the ranking changes. Reoptimize when testing a policy that can adapt. Hold actions fixed when testing an already committed schedule. Label which comparison was run.

For a fixed schedule, a 200 NOK gain and 4 MWh of extra throughput imply a break-even incremental fee of 50 NOK/MWh, all else equal. Check values on each side. When inputs interact, test a credible joint scenario. A range of scenario outcomes carries no probability guarantee on its own.
