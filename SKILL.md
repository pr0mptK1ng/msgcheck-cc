---
name: msgcheck-cc
description: Check a commit message against Conventional Commits before committing. Use when the user asks to write, fix, or check a commit message, or to set up a commit-msg hook.
---

# msgcheck-cc

Use this skill to make a commit message follow Conventional Commits (`type(scope)!: subject`).

## Steps

1. Get the draft message. Write it to a file, for example `.git/COMMIT_EDITMSG`, or pipe it in.
2. Run the checker from the repo root:
   - `msgcheck-cc check <file>`, or
   - `echo "<message>" | msgcheck-cc check`
3. If it reports problems, fix only the lines it names. Keep the user's meaning. Do not add scope, body, or breaking markers the user did not ask for.
4. Re-run the check until it exits 0.

## Rules

- Type: one of `feat fix docs style refactor perf test build ci chore revert`.
- Header at most 72 characters, no trailing period.
- One blank line between the header and the body.
- `!` after the type or scope marks a breaking change; say so in the body.

## Do not

- Do not commit. This skill only checks messages.
- Do not rewrite history to fix an old message unless the user asks.
