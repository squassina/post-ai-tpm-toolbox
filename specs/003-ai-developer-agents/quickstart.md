# Quickstart: Validate the Agents Page and the Sprint Board

1. Run `python3 check.py` from the repository root. Expect `ok`.
2. Compare the page, the template and `README.md`. Expect the same roles, and the same people who accept work (SC-004).
3. Run `git diff main -- starter/.claude/settings.json`. Expect no output (SC-006).
4. In a throwaway Git repository with made-up code and no remote, use the page's first prompt on one small task. Expect a
   branch of its own, a test, no change to the main branch, and no change that the task did not need.
5. Use the page's second prompt on a change with a planted mistake and a passing test. Expect it to find the mistake and
   change nothing.
6. OWNER: give the page, the template and the tool library's task list to a Dev Lead who has not seen them. Expect a filled-in
   board in 20 minutes or less, one responsible Dev for each agent task, and no risky task with an agent (SC-001, SC-002).
7. OWNER: show that board to a TPM. Expect them to name the tasks that wait for review in 2 minutes or less (SC-003).

## Results

Steps 4 and 5 ran once each on 2026-12-25, with Claude Code 2.1.358, on a made-up task in local repositories without a remote.

- **Step 4**, with `claude --worktree` and the first prompt: the agent worked on its own branch, added tests that failed before
  the change, and left the main branch alone. It changed only the code file and its test file, as the task needed.
- **Step 5**, with the second prompt: the review found both planted mistakes and a function that nobody asked for. It
  changed no tracked file and made no commit. An untracked `__pycache__` folder was there afterwards.

Not tested: opening a pull request, branch protection, and the approval questions of the kit.
