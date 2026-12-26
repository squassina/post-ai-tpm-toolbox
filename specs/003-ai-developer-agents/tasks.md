---

description: "Task list for AI Developer Agents in the Build Sprint"
---

# Tasks: AI Developer Agents in the Build Sprint

**Input**: Design documents from `/specs/003-ai-developer-agents/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, quickstart.md

**Tests**: `check.py` protects the main rules. `quickstart.md` has the other checks.

**Organization**: Tasks are grouped by user story, so each story can be checked alone.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependency on unfinished tasks)
- **[Story]**: The user story the task belongs to
- **OWNER**: Needs the repository owner, because it needs a person's judgment
- Paths are relative to the repository root. `data-model.md` and `quickstart.md` mean the files in
  `specs/003-ai-developer-agents/`. "The page" means `docs/build-with-agents.md`

## Where this stands (2026-12-26)

Pull request 13 is merged, with the page, the template and the checks. T016 and T017 are open, and both need the owner.

Not tested: opening a pull request, branch protection, and the approval questions of the kit.

---

## Phase 1: Foundational

- [X] T001 [P] Create `starter/tpm/templates/sprint-board.md` from "Sprint board" in `data-model.md` (FR-012, FR-013)
- [X] T002 [P] Start `docs/build-with-agents.md` with what an agent is, the customer agreement, the roles and the limits (FR-002, FR-003, FR-004, FR-006, FR-011, FR-016)

---

## Phase 2: User Story 1 - Split the sprint between people and agents (Priority: P1)

- [X] T003 [US1] Add to the page the criteria for each kind of worker, the rule for tasks that change the same files, and the tool library example (FR-005, FR-010, FR-015)
- [X] T004 [P] [US1] Link to the page from `README.md`, `docs/sprint-with-ai.md` and `docs/setup.md`, and add the template to `specs/002-tpm-starter-kit/data-model.md` (FR-001)

---

## Phase 3: User Story 2 - Give a task to an agent and review the result (Priority: P2)

- [X] T005 [US2] Add to the page the assigning prompt, the review list and the review prompt (FR-007, FR-008)
- [X] T006 [US2] Add to the page the section "With Claude Code", with the approval settings of the kit (FR-014, FR-015)
- [X] T007 [US2] Run steps 4 and 5 in `quickstart.md`, and record the results there and on the page

---

## Phase 4: User Story 3 - Follow status and stop work that goes wrong (Priority: P3)

- [X] T008 [US3] Add to the page how to follow the board, limit waiting reviews and stop an agent (FR-009)

---

## Phase 5: Polish

- [X] T009 Add `agents()`, the word limit of the page and the new template to `check.py`
- [X] T010 Cut the page to 1,200 words or less, and add who does the work when the agreement does not allow AI, and who decides about a new dependency (FR-001, FR-011)
- [X] T011 Break each rule of `agents()` in a temporary copy, one at a time, and correct the rules and messages that do not help
- [X] T012 Compare the page, the template and `README.md` in roles, limits and who accepts work (SC-004)
  - One difference, corrected: the page did not say that the TPM accepts the status
- [X] T013 Run `python3 check.py`, and confirm that `starter/.claude/settings.json` did not change (SC-005, SC-006)
  - The network of that session blocked 18 links. T015 covers them
- [X] T014 OWNER: read the full change before merge, as the constitution requires
- [X] T015 OWNER: confirm before merge that the check on GitHub prints `ok`. If it lists links that were not checked, open them
- [ ] T016 [US1] OWNER: run step 6 in `quickstart.md` with a Dev Lead who has not seen the page, and record the time and the result there (SC-001, SC-002)
- [ ] T017 [US3] OWNER: run step 7 in `quickstart.md` with a TPM, and record the time there (SC-003)

---

## Dependencies & Execution Order

- T014 and T015 come before the merge. T016 and T017 can come after it.
- T017 needs the filled-in board from T016.

## Choices made without the owner

- The page lists the roles as bullets, because a table used more of the word limit. The two tested prompts did not change.
- If the agreement does not mention the code, the page says to ask. This is an edge case in `spec.md`.
- `check.py` compares every line of a limit, not only the first. A second line could hide a difference.
