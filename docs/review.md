# Review a documentation change

Start with a problem a reader can reproduce. For example, a command may assume
the wrong working directory. Record the directory and the error before editing.

## Before editing

1. Run `git status --short --branch`. If it lists unrelated changes, keep them
   separate and start in a clean working tree.
2. Run `git fetch origin` and create a branch from the current default branch.
   For the example above, use `git switch -c docs/working-directory origin/main`.
3. Copy the failing instructions into a disposable test directory. Use sample
   data and review commands before running them.

## Verify the fix

Repeat the same steps after the edit. Write down the observed result and compare
it with the expected result. Check relative links from the rendered page, then
view the page at phone width to catch hard-to-read command blocks.

Stage only the intended file. For a README edit, run these commands from the
repository root.

```sh
git add -- README.md
git diff --cached --check
git diff --cached
git status --short
```

The whitespace check should produce no output. The staged diff should contain
only the intended correction. If you staged the wrong file, use
`git restore --staged -- README.md` to unstage it without discarding edits.

## Handoff and recovery

Describe the original failure, the change and the verification steps in the
pull request. Follow all branch rules and wait for required checks. If a
merged instruction turns out to be wrong, prepare a correction or a revert
pull request. Preserve shared history.
