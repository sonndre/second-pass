# Review a change

Establish the base, candidate, uncommitted edits and review scope. Start from the behavior the change promises.

- For cleanup, run `deslop`. Edit only within the requested scope. Use `unslop` for a requested prose edit.
- For effects outside the diff, run `blast-radius` on the changed contract. Follow a real consumer across the boundary.
- For an adversarial review, run `interrogate` against the same candidate. Reproduce claims before accepting them. Do not give reviewers the conclusion you expect.

If you edited anything, run `verify` on the affected behavior and inspect the final diff. If the task was review only, return findings with replay steps and keep the worktree intact. A clean review can end with what was checked and what remains uncertain.
