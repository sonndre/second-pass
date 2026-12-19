# Design and build

Start with a real caller and the first observable acceptance case. If the proposed mechanism is negotiable, use `simplify`. Where ownership, boundaries or migration matter, use `architect` to decide which component owns the change. A design-only request ends with the recommendation and its trade-off.

For a shared contract, identify downstream readers before editing the producer. Implement one usable path through the existing interface. Once the candidate exists, run `blast-radius` against those readers. Keep a compatible reader or migrate affected consumers together. Remove an old path only after accounting for its callers.

Check the diff for accidental complexity. Use `deslop` on the part you changed if warranted. Run `verify` on the user path and one meaningful failure or boundary. Use `interrogate` for a consequential unresolved assumption, then replay confirmed findings before repairing them.
