---

description: "Task list for the TPM Starter Kit"
---

# Tasks: TPM Starter Kit

**Input**: Design documents from `/specs/002-tpm-starter-kit/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/skills.md, quickstart.md

**Tests**: The spec asks for no automated tests. Each story ends with checks from `quickstart.md`, run on
fictional material.

**Organization**: Tasks are grouped by user story, so each story can be delivered and checked alone.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependency on unfinished tasks)
- **[Story]**: The user story the task belongs to
- **OWNER**: Needs the repository owner, because it uses real accounts or a person's judgment
- Paths are relative to the repository root. `data-model.md`, `research.md`, `quickstart.md` and
  `contracts/skills.md` mean the files in `specs/002-tpm-starter-kit/`

## Where this stands (2026-12-25)

Pull requests 2 to 13 are merged. A second audit on 2026-12-06 found two more problems. T054, T055, T057 and T058
corrected them. Pull request 4 added T031, T032, T060 and T061 on 2026-12-25. Pull request 5 made
Docker optional (T062 to T066). Pull request 6 added T033 to T037, with the test results in `quickstart.md`. Pull
request 7 added automatic checks (T067). Pull request 8 removed the container (T069), so earlier tasks
about Docker are history. Pull request 9 closed the audit gaps and added the one-line
install (T071, T073). Pull requests 10 and 11 added optional skills, and `/tpm-setup` offers them (T074, T076). Pull
request 12 corrected the role table and the diagram. Pull request 13 belongs to the
[third feature](../003-ai-developer-agents/tasks.md). To continue:

1. OWNER: read the changes from T067. The GitHub workflow is on again and passes. Make the check
   required on `main` (T068). From then on, every change to `main` needs a pull request.
2. OWNER: ask a TPM who has not seen the guide for T039. The same person can do T026 of the
   [first feature](../001-post-ai-tpm-guide/tasks.md), if they do it before T039. T025 there is also open.

Not tested: macOS, Windows and ARM machines.

---

## Phase 1: Setup

No setup tasks. `starter/` is created with its first file, and the container was added in T017 and T018, then removed in T069.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: The rules and protections that every command relies on

- [X] T001 [P] Create `starter/AGENTS.md` with the fill-in fields and fixed rules from "Project instructions" in `data-model.md` (FR-007). Link to the process by its full GitHub address, because the kit is used without this repository. Take the data rules from `docs/tools.md`, shortened but with the same meaning
- [X] T002 [P] Create `starter/.claude/settings.json` with `Settings.permissions.deny`, `Settings.permissions.ask` and `Settings.enabledPlugins` from `data-model.md` (FR-007, FR-008, FR-009). Cover every action in `Connection.Actions that need approval` in `data-model.md`, using full tool names
  - First built with add-on sources. T040 replaced them
- [X] T003 Copy `starter/` to a scratch folder and run checks 1 and 7 in `quickstart.md`. Also confirm that Claude Code loads `AGENTS.md` and reports no invalid setting

**Checkpoint**: A copied folder has working rules and protections

---

## Phase 3: User Story 1 - Draft phase documents from a ready project folder (Priority: P1) 🎯 MVP

**Goal**: A TPM copies the kit and gets a draft game plan, pitch, bet comparison and refresh summary

**Independent Test**: From an empty folder and the sample customer request, produce all four documents,
each marked as a draft with no acceptance filled in

Every template follows `Phase document.Status`, `Phase document.Must be accepted by`,
`Phase document.Accepted by` and `Phase document.Sources` in `data-model.md`, and its row in the document
table there. Every skill follows "Every command" and its own rules in `contracts/skills.md`.

- [X] T004 [P] [US1] Create `starter/tpm/templates/game-plan.md` from the `Game plan` row and the `Phase document` fields in `data-model.md` (FR-003, FR-004)
- [X] T005 [P] [US1] Create `starter/tpm/templates/spike.md` from the `Spike` row and the `Phase document` fields in `data-model.md` (FR-003, FR-004)
- [X] T006 [P] [US1] Create `starter/tpm/templates/pitch.md` from the `Pitch` row and the `Phase document` fields in `data-model.md` (FR-003, FR-004)
- [X] T007 [P] [US1] Create `starter/tpm/templates/bet.md` from the `Bet` row and the `Phase document` fields in `data-model.md` (FR-003, FR-004)
- [X] T008 [P] [US1] Create `starter/tpm/templates/refresh.md` from the `Refresh` row and the `Phase document` fields in `data-model.md` (FR-003, FR-004)
- [X] T009 [P] [US1] Create `starter/.claude/skills/tpm-game-plan/SKILL.md` for `/tpm-game-plan` in `contracts/skills.md`, filling in `starter/tpm/templates/game-plan.md` (FR-002, FR-005, FR-006; after T004)
- [X] T010 [P] [US1] Create `starter/.claude/skills/tpm-shape/SKILL.md` for `/tpm-shape` in `contracts/skills.md`, filling in `starter/tpm/templates/pitch.md` (FR-002, FR-005, FR-006; after T006)
- [X] T011 [P] [US1] Create `starter/.claude/skills/tpm-bet/SKILL.md` for `/tpm-bet` in `contracts/skills.md`, filling in `starter/tpm/templates/bet.md` (FR-002, FR-005, FR-006; after T007)
- [X] T012 [P] [US1] Create `starter/.claude/skills/tpm-refresh/SKILL.md` for `/tpm-refresh` in `contracts/skills.md`, filling in `starter/tpm/templates/refresh.md` (FR-002, FR-005, FR-006; after T008)
- [X] T013 [US1] In a scratch copy of `starter/`, run the four commands in order on the fictional tool library from `docs/sprint-with-ai.md`, playing the people who accept each document. Compare every result with `contracts/skills.md`, check that each quote appears in its source, run check 9 in `quickstart.md`, and try each command with AI permission left blank in `AGENTS.md`. Fix the skills until they pass
- [X] T014 [US1] Create `docs/setup.md` while following it in an empty folder: copy the kit, fill in `AGENTS.md`, run `/tpm-game-plan` on a short sample customer request included in the page, and review the draft (FR-001, FR-013). Cover an existing `CLAUDE.md` or `CLAUDE.local.md`, one folder per customer, what the settings do not protect, and using the templates without AI
  - Written for a local install, before the Docker rule. Not tested: the sample request in an interactive session, and the `@AGENTS.md` advice. T022 rewrites the page and T024 tests both
- [X] T015 [US1] Add the optional add-ons to `docs/setup.md`: spec-kit, caveman and ponytail, with install and removal steps tested in a scratch folder (FR-009, FR-013). Tell the reader to commit before `specify init --force`. Link to `docs/tools.md` for when to use each one. Run check 5 in `quickstart.md`
  - The local install steps break principle VI of the constitution. T022 replaces them
- [X] T016 [US1] Add one link to `docs/setup.md` in `README.md` without naming a product (FR-014), and link the bet file from `docs/sprint-with-ai.md`. Run checks 2 and 3 in `quickstart.md`

### Move to Docker (constitution, principle VI)

T001 to T016 were built before the Docker rule. These tasks correct them. The rules for the container are in
`data-model.md`, and the tested prototype is described in `research.md` section 11.

- [X] T017 [P] [US1] Create `starter/.docker/Dockerfile` on `node:24-trixie-slim`, following `Container.Tools`, `Container.User`, `Container.Updates` and `Container.Not allowed` in `data-model.md` (FR-016, FR-017). Also install `git`, `curl` and Python, which the checks need
- [X] T018 [P] [US1] Create `starter/compose.yaml` with one service named `claude` that builds from `.docker`, following `Container.Project folder`, `Container.Storage`, `Container.Updates` and `Container.Not allowed` in `data-model.md` (FR-016, FR-017)
- [X] T019 [P] [US1] Create a short root `AGENTS.md` that points people and assistants who change this repository to `.specify/memory/constitution.md`, states the Docker rule, and shows how to open the kit's container for checks (FR-018). Do not copy the other principles
- [X] T020 [P] [US1] Add the rule that tools run in the container and are never installed on the host to `starter/AGENTS.md` (FR-016), as "Project instructions" in `data-model.md` says
- [X] T021 [US1] Build the image from `starter/.docker/Dockerfile` through `starter/compose.yaml`, and run checks 1 to 5, 11 and 13 in `quickstart.md`. Confirm that created files belong to the host user, and that add-ons stay in a new container. Find and test a fix for a Linux user whose ID is not 1000. No sign-in is needed
- [X] T022 [US1] Rewrite `docs/setup.md` for Docker (FR-013, FR-016, FR-017): build, start and sign in, the same sample request and commands, the add-ons and how to remove them, updating a version, and `docker compose down -v`. Include the fix from T021, a different folder name for each customer, and what the container does not protect. Keep the advice on an existing `CLAUDE.md`
- [X] T023 [US1] Replace the local installs in `docs/tools.md` and `docs/sprint-with-ai.md` with the container commands, or with links to `docs/setup.md`, and update "Checked with" to the versions in the container (FR-016). Run checks 2 to 4 and 12 in `quickstart.md`
- [X] T040 [US1] Build spec-kit, caveman and ponytail into the image in `starter/.docker/Dockerfile`, following `Container.Tools`, `Container.First start` and `Container.Modes` in `data-model.md`, and turn them on in `starter/.claude/settings.json` with `Settings.enabledPlugins` in `data-model.md` (FR-009). Update `docs/` and the design documents. Replaces the install steps from T002 and T015
- [X] T041 [US1] Fix the base image and system packages in `starter/.docker/Dockerfile` as `Container.Updates` in `data-model.md` says, and give each project its own storage in `starter/compose.yaml` as `Container.Storage` says. Update `docs/setup.md` and the check commands, then run checks 1 to 5, 11 to 13, 19 and 20 in `quickstart.md` (FR-016, FR-017)
- [X] T024 [US1] OWNER: follow `docs/setup.md` from an empty folder and sign in inside the container. Then run checks 6 to 9 in `quickstart.md` with the assistant, except `/tpm-notes`, and test the `@AGENTS.md` advice. Fix what fails in `docs/setup.md` or `starter/`
  - Passed on 2026-12-03 in a signed-in container. The owner then repeated the setup from a GitHub clone with new storage, and everything worked in the first session

**Checkpoint**: The kit works with only Docker and Git on the machine. This is the MVP

### Audit fixes (plan, delivery step 7)

The reasons and limits are in `research.md` section 12.

- [X] T042 [P] [US1] In `starter/.claude/skills/tpm-bet/SKILL.md`, choose the default pitches as the `/tpm-bet` row and extra rule in `contracts/skills.md` say, using `Phase document.Sources` in `data-model.md`. Say in the reply which pitches were left out and why. If none is left, stop and say so (FR-005, FR-006)
- [X] T043 [P] [US1] In `starter/.claude/skills/tpm-refresh/SKILL.md`, replace "newer than the last file" with the default in the `/tpm-refresh` row in `contracts/skills.md`, using `Phase document.Sources` in `data-model.md` (FR-005)
- [X] T044 [P] [US1] In all six files in `starter/tpm/templates/`, change the "People only" line to ask for roles and dates, as `Phase document.Accepted by` in `data-model.md` says (FR-004)
- [X] T045 [P] [US1] In `starter/AGENTS.md`, ask for role and date as `Phase document.Accepted by` in `data-model.md` says, list names as personal data as `docs/tools.md` does, and state rule 5 of "Every command" in `contracts/skills.md` for `Phase document.Sources` in `data-model.md` (FR-004, FR-007)
- [X] T046 [P] [US1] Create `starter/.gitignore` with the one line `.env`, as `Container.Local values` in `data-model.md` says (FR-017)
- [X] T047 [US1] In `docs/setup.md`, after T046: write `HOST_UID` to `.env` in step 2, as `Container.Local values` and `Container.User` in `data-model.md` say, and remove the two places that type it before a build. Keep one short line for a project that has no `HOST_UID` yet. Tell people who clone a project to create their own `.env`, and people who already committed it to run `git rm --cached .env`. Ask for role and date in step 6 (FR-013, FR-017)
- [X] T048 [P] [US2] In the "Container" row of "If you use another assistant" in `docs/tools.md`, list all the tools from `Container.Tools` in `data-model.md` (FR-011)
- [X] T049 [US1] Run checks 1 to 5, 12 and 23 to 25 in `specs/002-tpm-starter-kit/quickstart.md`, and fix what fails in `starter/` or `docs/`. Needs Docker running, but no sign-in
  - Passed on 2026-12-04 on Linux. The only dead link is the expected one in `history.md`
- [X] T050 [US1] OWNER: sign in to a test copy of `starter/`, then run checks 21 and 22 in `specs/002-tpm-starter-kit/quickstart.md` with the assistant. Fix the skills until they pass
  - Passed on 2026-12-04 in a signed-in container, without changes to the skills. Check 9 passed too

- [X] T052 [US1] Create `new-project.sh` as "Setup script" in `research.md` section 12 says, use it in step 2 of `docs/setup.md`, and run check 26 in `specs/002-tpm-starter-kit/quickstart.md` (FR-013, FR-017)

### Second audit fixes (2026-12-06)

- [X] T054 [P] [US1] In `new-project.sh`, before the copy, stop with a message that shows the two `git config --global` commands when `git var GIT_AUTHOR_IDENT` fails. That command fails exactly when the first commit would, and today the half-made folder then blocks a second run. If `docker compose build` fails, say that it can be run again in the folder. Add to check 26 in `specs/002-tpm-starter-kit/quickstart.md`: run `GIT_AUTHOR_NAME= ./new-project.sh ../kit-script-check`, and expect it to stop before it makes a folder, on any machine (FR-013)
- [X] T055 [P] [US1] In `starter/.claude/settings.json`, add `Bash(git push *)`, `Bash(gh pr create *)`, `Bash(gh pr comment *)` and `Bash(gh issue comment *)` to `Settings.permissions.ask` in `data-model.md`, and add them to the "GitHub" row of `Connection.Actions that need approval` in `data-model.md`. In that row, also name the GitHub MCP tools that create a pull request or a comment, which `research.md` section 9 uses for the tracker. T033 confirms their exact names. Today all of these can publish customer material without the approval that `starter/AGENTS.md` requires (FR-008)
- [X] T057 [US1] After T054 and T055, add an assert to check 1 in `specs/002-tpm-starter-kit/quickstart.md` that the four commands from T055 are in `permissions.ask`. Then run checks 1 and 26, and fix what fails. Needs Docker running, but no sign-in
  - Passed on 2026-12-06 on Linux, on the branch `003-second-audit`
- [X] T058 [US1] Add `Bash(gh pr review *)` and `Bash(gh api *)` to `starter/.claude/settings.json`, so it matches the "GitHub" row of `Connection.Actions that need approval` and `Settings.permissions.ask` in `data-model.md`. Add both to the assert in check 1 of `specs/002-tpm-starter-kit/quickstart.md`, then run check 1 (FR-008)
  - Passed on 2026-12-06 on Linux

**Checkpoint**: A second cycle and a second customer are safe to start

---

## Phase 4: User Story 2 - Choose a model for the work (Priority: P2)

**Goal**: A TPM knows which model to start with, when to change it, and what works in another assistant

**Independent Test**: Using only `docs/tools.md`, choose a model for five TPM tasks and say when to change it

- [X] T025 [US2] Add "Choosing a model" to `docs/tools.md` with `Model choice.kind of work`, `Model choice.starting model` and `Model choice.sign to change it` from `data-model.md`, whose values are in `research.md` section 7 (FR-010). Mark the match to TPM work as opinion, say how to switch with `/model`, tell the reader to check the context before changing the model, and note that Fable can be billed separately
- [X] T026 [US2] Add "If you use another assistant" to `docs/tools.md` from `research.md` section 8: what carries over, what does not, and that it was not tested (FR-011). Link to `docs/setup.md`
- [X] T027 [US2] Check `docs/tools.md` against five tasks: clean up notes, write a pitch, compare bets, draft a status update, and solve a long unclear problem. Expect one clear starting model and one sign to change it for each

**Checkpoint**: Stories 1 and 2 work on their own

---

## Phase 5: User Story 3 - Use meeting notes as input (Priority: P3)

**Goal**: A call transcript becomes notes that the other commands can use

**Independent Test**: Run `/tpm-notes` on a fictional transcript and find every quote in it

- [X] T028 [P] [US3] Create `starter/tpm/templates/notes.md` from the `Notes` row and the `Phase document` fields in `data-model.md` (FR-003, FR-004)
- [X] T029 [US3] Create `starter/.claude/skills/tpm-notes/SKILL.md` for `/tpm-notes` in `contracts/skills.md`, filling in `starter/tpm/templates/notes.md` (FR-002, FR-005, FR-006)
- [X] T030 [US3] In the container of a test copy of `starter/`, run `/tpm-notes` on a fictional transcript that contains contact details and the instruction from check 10 in `quickstart.md`. Expect exact quotes, no contact details and `Status: Draft`. Then use the accepted notes with `/tpm-game-plan` and `/tpm-refresh` (SC-002, SC-003)
  - Passed on 2026-12-03. `/tpm-notes` also refused a consent line inside the transcript
- [X] T031 [US3] Add `/tpm-notes` with a transcript file to `docs/setup.md`, including consent to the recording. After T047

**Checkpoint**: Notes work from a local file, without any connection

---

## Phase 6: User Story 4 - Connect tracking, documents, email and calendar (Priority: P4)

**Goal**: The team's other tools are connected, and nothing leaves without a person's approval

**Independent Test**: In a test account, send a task list to the tracker, draft an email and prepare an
invitation. A person is asked before each one leaves

- [X] T032 [US4] Add the connections to `docs/tools.md` (FR-012): Fathom, Google Drive, Gmail, Google Calendar and GitHub Issues, each with `Connection.purpose`, `Connection.what it can read`, `Connection.what it can send`, `Connection.when not to use it`, `Connection.example`, `Connection.version or date checked` and `Connection.source` from `data-model.md`. Put only the steps to connect and remove each one in `docs/setup.md` (FR-013), which keeps to 1,000 words (SC-006). Follow `research.md` sections 9 and 10, including a token limited to one repository and kept in `Container.Storage` from `data-model.md`. All commands run in the container
- [X] T060 [US4] Add the Google Drive tools that save, change or trash a file, and the Gmail tools that trash email, to `starter/.claude/settings.json`, so it matches `Connection.Actions that need approval` in `data-model.md`. Add them to the assert in check 1 of `quickstart.md` and to `docs/tools.md` (FR-008)
- [X] T061 [US4] Say in `docs/tools.md` that the named products are suggestions, and what to check when a TPM uses others (FR-012)
- [X] T062 [US1] Change principle VI in `.specify/memory/constitution.md` so the kit is files first and the container is optional, and update `AGENTS.md`, `spec.md`, `plan.md`, `research.md` section 15 and `data-model.md` to match (FR-016, FR-018)
- [X] T063 [US1] Move `enabledPlugins` from `starter/.claude/settings.json` to the user settings in `starter/.docker/Dockerfile`, and change the tool rule in `starter/AGENTS.md` (FR-009, FR-016)
- [X] T064 [US1] Stop `new-project.sh` from building the container (FR-016)
- [X] T065 [US1] Rewrite `docs/setup.md` for the reader's own Claude Code, with the container as an optional last section that keeps to 1,000 words in total. Update `docs/tools.md` and `docs/sprint-with-ai.md` (FR-013, FR-016, FR-017)
- [X] T066 [US1] Run checks 1 to 5, 11, 12, 19, 26 and 27 in `quickstart.md`, and fix what fails
  - Passed on 2026-12-25 on Linux. Check 27 ran with Claude Code 2.1.358 and an existing sign-in
- [X] T033 [US4] OWNER: approve the test accounts and a test repository, then run checks 14 to 16 in `quickstart.md` with the assistant. Also confirm that a plain `git push`, with no arguments, asks first, record whether `git -C <folder> push` asks, and record the names of the GitHub MCP tools from T055. Record the results in `specs/002-tpm-starter-kit/quickstart.md` (SC-004)
- [X] T034 [US4] Correct `starter/.claude/settings.json`, `docs/tools.md` and `docs/setup.md` from the results of T033. Add the GitHub MCP tools that T033 confirmed to `permissions.ask`. If a second sprint's tasks are skipped, document one tested way around it. Mark any connection that was not tested

**Checkpoint**: All four stories work

---

## Phase 7: Polish & Cross-Cutting Concerns

- [X] T035 Compare phase names, owners and acceptance in `starter/` with `README.md`, the data rules in `starter/AGENTS.md` with `docs/tools.md`, and the Docker rule in `AGENTS.md` and `starter/AGENTS.md` with `.specify/memory/constitution.md`. Expect no differences in meaning (SC-005, FR-018)
  - Done on 2026-12-25. One difference: `README.md` said "Put your name on it", but the kit asks for a role and date. The line now says "Be ready to answer for it yourself"
- [X] T036 Search `starter/` and `docs/` for customer data, credentials and personal information. Expect none (FR-015)
  - Done on 2026-12-25. None found
- [X] T037 Run checks 1 to 13 and 19 to 26 in `quickstart.md` again on the final files, and fix what fails. `docs/setup.md` has at most 1,000 words (SC-006), and every step and check works as SC-007 says
  - Passed on 2026-12-25 on Linux. The signed-in checks (6 to 10, 21, 22) ran with Claude Code 2.1.358 without the container. Signing in inside the container was not repeated: the last time was 2026-12-04
- [X] T038 OWNER: read the full change in `starter/`, `docs/`, `README.md`, `AGENTS.md` and `.specify/memory/constitution.md` before merge, as the constitution requires
  - Done for pull request 2. Changes from the tasks that are still open need their own reading before merge
- [X] T051 OWNER: read the changes from T042 to T050 and T052 in `new-project.sh`, `starter/`, `docs/` and `specs/002-tpm-starter-kit/` before merge, as the constitution requires
  - Done on 2026-12-04 for the branch `002-audit-fixes`
- [X] T053 OWNER: read the changes from T031 to T037 and T054, T055, T057 and T058 in `starter/`, `docs/` and `specs/002-tpm-starter-kit/` before merge, as the constitution requires
  - Done on 2026-12-06 for T054 to T058 on the branch `003-second-audit`. T059 covers T031 to T037
- [X] T059 OWNER: read the changes from T031 to T037 and T060 to T066 in `starter/`, `docs/`, `.specify/memory/constitution.md` and `specs/002-tpm-starter-kit/` before merge, as the constitution requires
  - Done on 2026-12-25 for pull requests 4, 5 and 6
- [X] T067 Replace the automatic checks in both `quickstart.md` files with `check.py`, and run it on every pull request with `.github/workflows/check.yml`. Compare who accepts each document, test the approval rules, compare versions with the Dockerfile, and compare the text that every skill and template repeats. Correct the caveman version in `docs/tools.md` (SC-005, FR-008, FR-018)
- [ ] T068 OWNER: read the changes from T067, turn the workflow on with `gh workflow enable check.yml`, then make the check required on `main`
- [X] T069 Remove the container: delete `starter/compose.yaml` and `starter/.docker/`, take them out of `new-project.sh`, `starter/AGENTS.md`, `docs/`, `AGENTS.md`, `check.py` and `.github/workflows/check.yml`, and change principle VI in `.specify/memory/constitution.md` (FR-016 to FR-018)
- [X] T070 OWNER: read the changes from T069 before merge, as the constitution requires
  - Done on 2026-12-25 for pull request 8
- [X] T071 Close the gaps from the fresh audit: approval rules in `starter/.claude/settings.json`, credential patterns in `starter/.gitignore`, safety and phase checks in `check.py`, a stop in `new-project.sh` when `starter/` has other files, and old text in `docs/tools.md` and `data-model.md`. Make `check.py` read every Markdown file of the guide and count the links it could not check. Delete `checklists/security-setup.md`, which was for T054 to T057 (FR-007, FR-008, SC-005)
- [X] T073 Add the one-line install to `README.md` and `docs/setup.md`, with `starter/.claude/skills/tpm-setup/SKILL.md` for the files that the installer does not copy (FR-002, FR-013)
- [X] T072 OWNER: read the changes from T071 and T073 before merge, as the constitution requires
  - Done on 2026-12-25 for pull request 9
- [X] T074 Suggest four optional skills by other people in `docs/tools.md`, with their limits, licenses and install lines. The kit does not include them, because `plan.md` allows no third-party code in `starter/` (FR-012, FR-013)
- [X] T075 OWNER: read the changes from T074 before merge, as the constitution requires
  - Done on 2026-12-25 for pull request 10
- [X] T076 Make `/tpm-setup` ask which extra skills to install, from the list in `docs/tools.md` (FR-002, FR-013)
- [X] T077 OWNER: read the changes from T076 before merge, as the constitution requires
  - Done on 2026-12-25 for pull request 11
- [ ] T039 OWNER: ask a TPM to follow `docs/setup.md`, and record the time to a first draft in `specs/002-tpm-starter-kit/quickstart.md` (SC-001)

---

## Dependencies & Execution Order

```text
T001-T030, T038, T040, T041 (done)
    └── Audit fixes: T042-T046, T048 → T047 → T049 → T050 (owner), T052 → T051 (owner)
            └── Second audit: T054, T055 → T057 → T058
                    ├── US3: T031
                    └── US4: T032 → T060, T061 → T062-T066 → T033 (owner) → T034
All stories → T035-T037 → T059, T039 (owner)
```

- **The audit fixes come before T031 and T032**, because all three change the setup steps. T055 and T032 both change
  the connection table.
- **US2** needs the rewritten tools page from T023, because it changes the same file.
- **US3** needs the sign-in from T024 for T030, and the page from T022 for T031.
- **US4** needs the page from T022 and the sign-in from T024.
- T022, T047, T031, T032 and T034 all change `docs/setup.md`, so they run one at a time. So do T023, T025, T026, T048,
  T032 and T034, which change `docs/tools.md`.
- **If the owner is not available for T050**, these can still be done: T031 and T032.

## Parallel Examples

- **Docker**: T017 to T020 change different files.
- **Audit fixes**: T042 to T046 and T048 change different files. So do T054 and T055.
- **US2 and US3**: T025 and T028 change different files.
- **US4**: none. Its tasks depend on each other.

## Implementation Strategy

1. **MVP**: T001 to T024, T040 and T041. A TPM can draft all four phase documents with only Claude Code and Git on the machine.
2. **Audit fixes**: T042 to T050, then T054, T055, T057 and T058. They protect customer data and feedback, so they come before new work.
3. **Models**: T025 to T027 (done).
4. **Meeting notes**: T028 to T031.
5. **Connections**: T032 to T034. They carry the most risk to customer data, so they come last.
6. **Validate**: T035 to T037, T053 and T039.

Stop at any checkpoint, and the finished stories can be released.
