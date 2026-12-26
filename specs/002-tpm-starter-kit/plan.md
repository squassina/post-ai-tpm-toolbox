# Implementation Plan: TPM Starter Kit

**Branch**: `002-tpm-starter-kit` | **Date**: 2026-12-03, amended 2026-12-25 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/002-tpm-starter-kit/spec.md`

## Summary

Add a `starter/` folder that a TPM copies into a customer project. It holds project instructions, safe
default settings, five skills and six templates. A new setup page covers installation and connections,
and the tools page gains advice on choosing a model. spec-kit, caveman and ponytail are built
into the container from their own sources, not copied into the kit. The kit is plain files for the
reader's own Claude Code, and the container is optional.

The 2026-12-04 amendment adds delivery step 7, which corrects what an audit found in the finished parts. It adds no
new command or page. The reasons are in [research.md](research.md), section 12.

The 2026-12-06 amendment adds two more fixes to step 7 from a second audit. It adds no new file. The reasons are in
[research.md](research.md), section 13.

The 2026-12-25 amendment makes the container optional (step 10). The reasons are in [research.md](research.md),
section 15.

## Technical Context

**Language/Version**: Markdown, one JSON settings file, one Dockerfile and one Compose file

**Primary Dependencies**: Git and Claude Code 2.1.277 or later. In the optional container: Claude Code 2.1.335,
spec-kit 1.4.7 with its `github` extension 1.0.7, caveman 5.1.0 and ponytail 5.3.3, on
`node:24-trixie-slim`. Optional: claude.ai connectors

**Storage**: Files in the customer project folder. With the container, sign-in in a Docker volume for each project

**Testing**: The checks in [quickstart.md](quickstart.md), run on a fictional project

**Target Platform**: Claude Code, on the reader's machine or in the container. Templates work in any editor

**Project Type**: Documentation with a copyable project template

**Performance Goals**: From an empty folder to a first draft in 30 minutes or less

**Constraints**: Pages need no build step. No scripts, except the one-line
container entrypoint, `new-project.sh`, which the owner asked for on 2026-12-04, and `check.py`, which the owner
approved on 2026-12-25. No third-party code in `starter/`. No core step needs Docker.
`README.md` has at most 2,000 words and names no product. No customer data

**Scale/Scope**: 16 kit files, one new page, three changed pages, one root instruction file

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | How the plan meets it | Before research | After design |
| --- | --- | --- | --- |
| I. People Decide, AI Drafts | Drafts name the role that accepts them, and AI leaves the acceptance empty. Outgoing actions ask first | Pass | Pass |
| II. One Source per Fact | `README.md` stays the source. Kit owners and acceptance are compared with it | Pass | Pass |
| III. Every Practice Is Usable | Each skill has a command, inputs, an output and a sample run | Pass | Pass |
| IV. Tools Serve the Process | Product details stay in `starter/` and `docs/`. Commands are tested | Pass | Pass |
| V. Short and Plain | One new page, for setup. Model advice goes in the existing tools page | Pass | Pass |
| VI. Files First, Container Optional | The kit is Markdown and one settings file. The container adds fixed versions and separate storage, and the setup page says what is lost without it | Fail: every step needed Docker | Pass, with delivery step 10 |

Content constraints: the pages still render on GitHub without a build step. The sample project is
fictional, and the kit repeats the customer permission rule because it is used without this repository.

## Project Structure

### Documentation (this feature)

```text
specs/002-tpm-starter-kit/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/skills.md      # What each command reads, writes and must not do
├── checklists/requirements.md
└── tasks.md                 # Created later by /speckit-tasks
```

### Source Code (repository root)

```text
starter/
├── .gitignore               # Keeps .env out of Git
├── compose.yaml             # Runs the container with this folder and its own storage
├── .docker/Dockerfile       # Claude Code and the add-ons at fixed versions
├── AGENTS.md                # Project facts, process link, data rules, how drafts are accepted
├── .claude/
│   ├── settings.json        # Credential file blocks, approval rules, add-ons turned on
│   └── skills/
│       ├── tpm-notes/SKILL.md
│       ├── tpm-game-plan/SKILL.md
│       ├── tpm-shape/SKILL.md
│       ├── tpm-bet/SKILL.md
│       └── tpm-refresh/SKILL.md
└── tpm/templates/
    ├── notes.md
    ├── game-plan.md
    ├── spike.md
    ├── pitch.md
    ├── bet.md
    └── refresh.md
docs/
├── setup.md                 # New: copy the kit, first draft, add-ons, steps to connect and remove
├── tools.md                 # Changed: choosing a model, other assistants, connection entries, kit link
└── sprint-with-ai.md        # Changed only if its first step needs a link to the bet file
check.py                     # New: the automatic checks
.github/workflows/check.yml  # New: runs check.py on every pull request
new-project.sh               # New: copies the kit, writes .env and commits
README.md                    # Changed: one link to the setup page
AGENTS.md                    # New: points people and assistants who change this repository to the rules
```

**Structure Decision**: The kit sits in its own folder so a copy does not bring this repository's
`specs/`, history or Spec Kit files into a customer project.

## Delivery Order

1. **Templates and instructions** (US1; FR-001, FR-003, FR-004, FR-007, FR-015): templates first,
   because the skills fill them in.
2. **Phase skills and settings** (US1; FR-002, FR-005 to FR-009): write the four phase skills, then run
   each on the fictional project.
3. **Setup page** (US1; FR-013, FR-014): write it while following it in an empty folder. This is the
   first usable version.
4. **Move to Docker** (US1; FR-016 to FR-018): add the two container files and the root `AGENTS.md`, add the
   rule to `starter/AGENTS.md`, rewrite the setup steps, and replace local installs in `docs/tools.md` and
   `docs/sprint-with-ai.md`. Build the add-ons into the image (FR-009), fix the
   system packages, and give each project its own storage. Repeat the setup and one command in the container. The
   owner signs in.
5. **Model advice** (US2; FR-010, FR-011): extend `docs/tools.md`.
6. **Meeting notes** (US3; FR-002, FR-006): add the skill and test it on a fictional transcript.
7. **Audit fixes** (US1, US3; FR-004, FR-005, FR-007, FR-011, FR-013, FR-017), before any new setup text:
   - `tpm-refresh` and `tpm-bet`: choose default inputs by "Sources", as `contracts/skills.md` says. State the
     "Sources" rule in `starter/AGENTS.md`.
   - `starter/.gitignore`: add it with `.env`. In `docs/setup.md`, write `HOST_UID` to `.env`, remove the repair
     steps, and tell people who clone a project to create their own `.env`.
   - "Accepted by": ask for role and date in the six templates, `starter/AGENTS.md` and `docs/setup.md`. Make the
     rule about names the same in `starter/AGENTS.md` and `docs/tools.md`.
   - `docs/tools.md`: list all the tools in the container.
   - Second audit (FR-008, FR-013): `new-project.sh` stops before the copy when Git cannot make a commit.
     `starter/.claude/settings.json` asks before a push, a pull request or a comment.
8. **Connections** (US4; FR-008, FR-012): document each one in `docs/tools.md`, with only the steps to connect and
   remove it in `docs/setup.md`. Tests that send or create anything need
   the owner's approval and a test account or repository.
9. **Validate** (SC-001 to SC-007): run [quickstart.md](quickstart.md).
10. **Container optional** (US1; FR-009, FR-016 to FR-018), before the tests in step 8: change principle VI, take the
    add-ons out of `starter/.claude/settings.json` and turn them on in the image, stop `new-project.sh` from
    building, and rewrite `docs/setup.md` with the container as its last section.

Steps 1 to 3 were built before the Docker rule, so step 4 corrected them. It came before all remaining work,
because later steps add more setup instructions.

## Complexity Tracking

No constitution violations remain in the design. Step 10 follows principle VI as amended in version 2.0.0.
