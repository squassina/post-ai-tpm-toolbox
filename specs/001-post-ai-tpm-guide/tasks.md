---

description: "Task list for the Post-AI TPM Guide"
---

# Tasks: Post-AI TPM Guide

**Input**: Design documents from `/specs/001-post-ai-tpm-guide/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, quickstart.md

**Tests**: The spec asks for no automated tests. Each story ends with a check from quickstart.md or
spec.md.

**Organization**: Tasks are grouped by user story, so each story can be delivered and checked alone.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependency on unfinished tasks)
- **[Story]**: The user story the task belongs to
- Paths are relative to the repository root. `data-model.md`, `research.md` and `quickstart.md` mean
  the files in `specs/001-post-ai-tpm-guide/`

## Phase 1: Setup

No setup tasks. The guide needs no build step, and `docs/` is created with its first page.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Keep the original text safe before `README.md` is replaced

- [X] T001 Append the full text of `README.md` at commit `b342ea8` to `history.md`, below the audit, under the heading `## Original TPM Toolbox`. Move its headings down to fit and change nothing else, including known mistakes (FR-012)
- [X] T002 Compare the copy in `history.md` with `git show b342ea8:README.md`. Expect only heading levels to differ, and the image link to `assets/tpm-toolbox.svg` to work

**Checkpoint**: The original is preserved. `README.md` can be replaced

---

## Phase 3: User Story 1 - Understand the post-AI process (Priority: P1) 🎯 MVP

**Goal**: A TPM learns the phases, lengths, roles, and where AI drafts and people decide, from one page

**Independent Test**: A TPM who has read only `README.md` can name the six phases in order, their
lengths, and who accepts the output of each

- [X] T003 [US1] Replace `README.md` with the new introduction: who the guide is for, what changes with AI, and credits with working links to Shape Up, the Microsoft engineering playbook and Agile (FR-014). Say that the three-week cycle is the author's proposal, not a measured result
- [X] T004 [US1] Add the cycle to `README.md`: a Mermaid diagram and a short text covering the one-time Game Plan and Spike, the first Shape, and the repeating three weeks (FR-002, FR-011). Follow `Phase.Length` and the Phase rules in `data-model.md`, and the days for week 3 in `research.md`. Do not set custom colors in the diagram
- [X] T005 [US1] Add one section per phase to `README.md` with inputs, steps, outputs, owner and exit condition (FR-001). Follow `Phase.Owner`, `Phase.Input`, `Phase.Output` and `Phase.Exit condition` in `data-model.md`. Include customer review of the work in every Build Sprint (FR-007)
- [X] T006 [US1] Add the role descriptions and participation table to `README.md` (FR-003), following the Role participation table and its rule in `data-model.md`
- [X] T007 [US1] Add what AI drafts and who accepts it, per phase, to `README.md` (FR-004). Follow `AI draft and acceptance.AI drafts` and `AI draft and acceptance.Accepted by` in `data-model.md`
- [X] T008 [US1] Add a section on the TPM's own work to `README.md`: what to hand to AI, what to review, and what to keep doing personally (FR-008)
- [X] T009 [US1] Add a short "When things do not go to plan" section to `README.md` covering the five edge cases in `specs/001-post-ai-tpm-guide/spec.md`, including running the phases without AI
- [X] T010 [US1] Check `README.md`: at most 2,000 words, process readable without knowing any named product, and no difference in phase names, lengths or roles between text, table, diagram and `data-model.md`

**Checkpoint**: `README.md` is usable alone. This is the MVP

---

## Phase 4: User Story 2 - Turn a bet into a sprint with AI (Priority: P2)

**Goal**: The TPM and Dev Lead can go from an approved bet to a reviewed specification, plan and task
list

**Independent Test**: A reader takes the sample bet, follows `docs/sprint-with-ai.md`, and ends with a
reviewed sprint package

- [X] T011 [US2] Write a fictional bet in `docs/sprint-with-ai.md` with problem, outline, risks, reason and a two-week limit. Use no real customer, person or company (FR-006)
- [X] T012 [US2] Run the sample bet through the five commands listed in `research.md`, in a scratch project outside this repository. Keep the output for use in `docs/sprint-with-ai.md`
- [X] T013 [US2] Write the steps in `docs/sprint-with-ai.md`: for each one, the command, the output, who accepts it and what that person checks (FR-005). Follow the Sprint package states and rules in `data-model.md` for work beyond the bet or over two weeks. Include a plain prompt for teams without spec-kit
- [X] T014 [US2] Add short excerpts of the T012 output to `docs/sprint-with-ai.md`, through to the task list, and show at least one correction made in review (FR-006)
- [X] T015 [US2] Link `docs/sprint-with-ai.md` from the Bet section of `README.md`, and link back for phase definitions instead of repeating them

**Checkpoint**: A reader can draft and review a sprint from a bet

---

## Phase 5: User Story 3 - Choose the right tool for the work (Priority: P3)

**Goal**: A TPM knows what each tool does, when it helps and when to leave it out

**Independent Test**: Using only `docs/tools.md`, a reader picks a suitable tool, or none, for five
common TPM tasks

- [X] T016 [P] [US3] Write entries for Claude, spec-kit, caveman and ponytail in `docs/tools.md` (FR-009), with every field of Tool entry in `data-model.md`. Start from the versions and sources in `research.md`, recheck the installed versions, and run each example once
- [X] T017 [US3] Add data rules to `docs/tools.md`: confirm customer permission before sharing project material with an AI tool, and what never to share (FR-010)
- [X] T018 [US3] Link `docs/tools.md` from `README.md`, with one sentence in `README.md` telling readers to confirm customer permission first

**Checkpoint**: The process and the tools can each be read alone

---

## Phase 6: User Story 4 - See where the process came from (Priority: P4)

**Goal**: A reader finds the original text, its audit and the reasons for the changes

**Independent Test**: Starting at `README.md`, a reader reaches the original text, the audit and the
summary of changes

- [X] T019 [US4] Add a "What changed and why" section at the top of `history.md`: cycle length, AI drafts with human acceptance, customer review in each cycle, role changes and the new page layout (FR-012)
- [X] T020 [US4] Add a result for each of the 10 audit findings to `history.md`: fixed, with where, or no longer relevant, with the reason (FR-013). Leave the audit text unchanged
- [X] T021 [US4] Link `history.md` from `README.md`

**Checkpoint**: All four stories are complete

---

## Phase 7: Polish & Cross-Cutting Concerns

- [X] T022 Run the automatic checks in `quickstart.md` on `README.md`, `docs/` and `history.md`, and fix what they find. The quoted `SPRINT-STRUCTURE` link is the only accepted 404
- [X] T023 Read `README.md`, `docs/sprint-with-ai.md`, `docs/tools.md` and `history.md` against `.specify/memory/constitution.md`, and fix any violation
- [X] T024 Remove the Sync Impact Report comment from `.specify/memory/constitution.md` before it is committed
- [ ] T025 Owner: view `README.md` on GitHub in light and dark themes, and read the full change before merge
- [ ] T026 Owner: ask a TPM who has not seen the guide to do the reader checks in `quickstart.md`, and record the result there (SC-002, SC-003)

### Case study (2026-12-29)

- [X] T027 [US4] Write `docs/case-study.md` from the design notes and the pull requests, and link it from `README.md` (FR-015)
- [X] T028 [P] Open `README.md` with what the guide offers, within 2,000 words. Add `SECURITY.md` and monthly updates of the
  GitHub actions
- [ ] T029 Owner: read the change before merge. Confirm that the first-person text in `docs/case-study.md` says what you mean

---

## Dependencies & Execution Order

### Phase Dependencies

- **Foundational (T001-T002)**: Blocks US1, because US1 replaces `README.md`
- **US1 (T003-T010)**: Starts after T002. Tasks run in order because they share `README.md`
- **US2 (T011-T015)**: T011-T014 can start at any time, using `data-model.md`. T015 needs US1
- **US3 (T016-T018)**: T016-T017 can start at any time. T018 needs US1
- **US4 (T019-T021)**: T019 and T020 need US1, US2 and US3, so they describe the finished guide
- **Polish (T022-T026)**: Needs all stories. T025 and T026 need a person

### Parallel Opportunities

The page work of US1, US2 and US3 is in different files and can run at the same time. The tasks that
link from `README.md` (T015, T018, T021) must run one at a time.

## Parallel Example: After T002

```text
Task: "T003-T010 Write the process in README.md"
Task: "T011-T014 Write the sprint page in docs/sprint-with-ai.md"
Task: "T016-T017 Write the tools page in docs/tools.md"
```

## Implementation Strategy

### MVP First

1. Complete T001-T002 to preserve the original.
2. Complete T003-T010.
3. Stop and have the owner read `README.md`. Later pages build on these phases and roles.

### Incremental Delivery

1. Add US2, then check that the sample bet works from start to finish.
2. Add US3, then check every example.
3. Add US4, then run the final checks.
