# Implementation Plan: Post-AI TPM Guide

**Branch**: `001-post-ai-tpm-guide` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/001-post-ai-tpm-guide/spec.md`

## Summary

Turn the original TPM Toolbox into a guide for TPMs who work with AI. The process keeps its six
phases and moves to a three-week cycle. AI drafts the specification, plan and task list for each
approved bet, and named people accept them. The result is Markdown: a rewritten `README.md`, two
detail pages and a history page.

## Technical Context

**Language/Version**: GitHub Flavored Markdown, with Mermaid for the diagram

**Primary Dependencies**: None to read the guide. Examples use Claude Code, spec-kit 1.4.7, caveman
4.2.0 and ponytail 5.3.3

**Storage**: Files in the git repository

**Testing**: Link, word count and consistency checks in [quickstart.md](quickstart.md), plus a read
by a person

**Target Platform**: GitHub, in light and dark themes

**Project Type**: Documentation

**Performance Goals**: The main page takes 10 minutes or less to read

**Constraints**: `README.md` has at most 2,000 words. No build step. No customer data in examples

**Scale/Scope**: Three reader pages and one history page

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | How the plan meets it | Before research | After design |
| --- | --- | --- | --- |
| I. People Decide, AI Drafts | Every phase and sprint step has a person who accepts the draft | Pass | Pass |
| II. One Source per Fact | Phase facts live in `README.md`. Other pages link to it. The diagram is text | Pass | Pass |
| III. Every Practice Is Usable | Phases have inputs, steps, outputs, owner and exit. Steps have commands | Pass | Pass |
| IV. Tools Serve the Process | Tool instructions are in `docs/`. Versions and sources are recorded | Pass | Pass |
| V. Short and Plain | Each page serves one user story. No extra roles or templates | Pass | Pass |

Content constraints are covered by FR-010 (customer permission), FR-014 (credits) and a fictional
sample bet.

## Project Structure

### Documentation (this feature)

```text
specs/001-post-ai-tpm-guide/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── checklists/requirements.md
└── tasks.md             # Created later by /speckit-tasks
```

There is no `contracts/` folder because the guide has no software interface.

### Source Code (repository root)

```text
README.md                # The guide: process, roles, cycle, AI and people, the TPM's work
docs/
├── sprint-with-ai.md    # From approved bet to task list, with the sample bet
└── tools.md             # Claude, spec-kit, caveman, ponytail, and data rules
history.md               # What changed, the audit, and the original text
assets/
├── tpm-toolbox.drawio   # Original diagram, unchanged
└── tpm-toolbox.svg      # Original diagram, unchanged
```

**Structure Decision**: One page per reader need. `README.md` defines the process without depending
on a product, and the `docs/` pages show how to do it with the named tools.

## Delivery Order

1. **Preserve the original** (US4, FR-012): copy the README text into `history.md` before anything
   overwrites it.
2. **Write the process** (US1, FR-001 to FR-004, FR-007, FR-008, FR-011, FR-014): rewrite `README.md`
   from [data-model.md](data-model.md). This is the first usable version.
3. **Write the sprint page** (US2, FR-005, FR-006): run the sample bet through spec-kit in a scratch
   project and use the real, reviewed output.
4. **Write the tools page** (US3, FR-009, FR-010): check each command against its installed version.
5. **Validate** (FR-013, SC-001 to SC-006): add the summary of changes to `history.md`, record the
   result of each audit finding, and run [quickstart.md](quickstart.md).

Step 1 comes first, although US4 has the lowest priority, because step 2 replaces the original text.

## Complexity Tracking

No constitution violations.
