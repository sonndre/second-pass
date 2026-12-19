---
name: deslop
description: Review or simplify a Git diff for unnecessary complexity, duplicated logic and local inconsistencies while preserving behavior. Apply edits when requested. Skip feature changes, general design planning and questions about whether AI wrote code.
---

# Simplify a change without losing its purpose

A review produces recommendations. A cleanup request permits focused edits. Keep a request to explain, inspect or suggest read-only. Never infer authorship from style.

## Establish the diff

Inspect the working state before touching files. Use the scope the user named.

| Scope | Starting point |
|---|---|
| Staged | `git diff --cached` |
| Unstaged tracked changes | `git diff` |
| All tracked local changes | `git diff HEAD` if there is a commit. Before the first commit, read `git diff --cached` and `git diff` separately. |
| Committed branch changes | `git diff <target>...HEAD` against the intended integration branch |
| Supplied patch | The patch and enough surrounding code to interpret it |

Use `git status --short` to see untracked files and mixed edits. An upstream branch may simply mirror the feature branch. If plausible bases would yield materially different changes, clarify the target. State the comparison used. Leave unrelated edits, staging and history alone. If the index and working copy disagree on a line you would edit, give a suggestion unless you can safely isolate the requested change.

## Challenge each proposed deletion

- Identify the exact burden. Look for a duplicate transformation, a wrapper with no distinct responsibility, unnecessary nesting, swallowed errors, a type escape or a comment that repeats a line. Compare nearby code and callers.
- Ask which input, side effect or guarantee makes the apparently redundant code necessary. Trace validation to every reachable boundary before removing a check. Keep comments that explain a domain constraint or a surprising choice. Repeated calls may observe different state.
- For an exception, find one input it protects and one neighboring input that must still work. For a refactor, preserve ordering, error behavior, public interfaces and observable output. Keep a disputed guard if its redundancy cannot be justified.

## Finish at the smallest supported change

When editing, establish a baseline and rerun the same meaningful checks after the smallest patch. Re-read the final diff, including the difference from the starting working copy. Check for unintended files or behavior changes. Avoid staging, committing, broad formatting and unrelated repairs.

Report the simplification and its evidence, or explain briefly why no change is justified. Separate suspected bugs and untested risks from cleanup. A shorter diff is useful only when it makes the relevant decision easier to understand.
