# Research: AI Developer Agents in the Build Sprint

## 1. How an agent can open a pull request without asking

- **Decision**: The kit's settings do not change. Teams that want this keep the code in a separate repository, without the
  kit. If the code and the kit share a repository, a person approves each push.
- **Rationale**: In Claude Code, a matching `ask` rule asks even when an `allow` rule also matches, and in every permission
  mode. Removing the rules from the kit would weaken every project (FR-014).
- **Correction to the approved plan**: The plan said "a separate copy of the repository, without the kit's settings". A copy
  contains the same committed settings, so it must be a separate repository.
- **Sources**: [permissions](https://code.claude.com/docs/en/permissions),
  [permission modes](https://code.claude.com/docs/en/permission-modes)

## 2. Limits that an agent cannot change

- **Decision**: Protect the main branch and require an approving review. Give agents access to one repository, with their own
  account.
- **Rationale**: A prompt can be ignored or overridden by text in the code. On GitHub, authors cannot approve their own pull
  requests, so an agent on a Dev's account would block that Dev's review.
- **Sources**: [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches),
  [required reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews)

## 3. Who accepts what

- **Decision**: The responsible Dev accepts each agent task and merges it. The Dev Lead accepts the split and, as `README.md`
  says, the code of the sprint.
- **Rationale**: It adds a check for each task without changing the acceptance in `README.md`.

## 4. The sprint board and acceptance

- **Decision**: The Dev Lead accepts the limits and the split once. People then update "Status" and "Result" without a new
  acceptance.
- **Rationale**: `starter/AGENTS.md` sets an accepted document back to `Draft` when the assistant changes it. A board changes
  every day, so people keep it up to date.

## 5. Opinion, not measurement

Stopping after two failed attempts, one waiting task for each Dev, and the criteria for choosing tasks are proposals. The
page says so once, at the top.

## 6. Separate copies of the files

- **Decision**: One Git worktree for each agent, and no two workers on the same files at the same time.
- **Rationale**: A worktree separates edits while the work runs, but not conflicts when it is merged.
- **Source**: [worktrees](https://code.claude.com/docs/en/worktrees)
