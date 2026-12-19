# Could the decision have been made at the time?

Choose one decision with a known cutoff. Record the time zone, when the action becomes binding and the forecast horizon. Separate the time an observation describes from the time the decision maker could first read that version. A corrected observation for yesterday may arrive tomorrow.

1. **Reconstruct the information set.** Check issue times, publication delays, revisions and as-of joins. Trace preprocessing and parameter selection as well as inference. A scaler fitted on the full dataset or a training label whose horizon ends after the cutoff can leak future outcomes into an otherwise chronological split.
2. **Replay from raw inputs in a disposable copy.** Freeze the initial state, random draws, code and settings. Repeat once without changes to establish reproducibility. Then change only information unavailable at the cutoff, including later revisions. Rebuild derived inputs and caches. Leave any forecast genuinely issued before the cutoff unchanged.
3. **Compare the committed action.** Check that the altered observations reached the replay. A score based on realized outcomes can change. A deterministic decision already committed at the cutoff should stay fixed. If it moves, trace the earliest changed input to distinguish leakage from a changed run setup. A stable result covers only that perturbation.

For example, a bid locks at 12:00. A 10:00 reading first released at 12:05 is unavailable for the bid. A forecast issued at 11:45 for tomorrow is available even though its target lies in the future.

Compare achievable strategies on the same eligible decisions, constraints, costs and information cutoffs. Keep a perfect-information comparison as a separate reference. When issue times, code or decision logs are absent, say which historical availability or behavior remains unverified.
