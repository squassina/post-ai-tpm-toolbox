# Feature Specification: Post-AI TPM Guide

**Feature Branch**: `001-post-ai-tpm-guide`

**Created**: 2026-12-03

**Status**: Draft

**Input**: User description: "Evolve the original TPM Toolbox into a guide that documents how a Technical Project Manager works in the post-AI era, using tools like Claude and skills like caveman, ponytail and spec-kit. The sprint structure is built using AI. The old toolbox (README.md) is the starting point and its audit is in history.md."

## Clarifications

### Session 2026-12-03

- Q: What cycle length should the post-AI version use? → A: Two weeks of build with the next shaping in parallel, then one week for bet and refresh.
- Q: What does "build the sprint structure using AI" mean? → A: AI drafts each sprint from the approved bet (spec, plan, tasks), and people review each step.
- Q: Do spikes continue during the first Shape? → A: Yes. The Devs need to learn the technology before
  the sprint starts.
- Q: Where does the guide live? → A: `README.md` becomes the new guide with detail pages in `docs/`. The original text moves to `history.md`.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Understand the post-AI process (Priority: P1)

A TPM opens the repository and learns the phases, how long each lasts, who takes part, and where AI
drafts and people decide.

**Why this priority**: Every other part of the guide depends on this shared process.

**Independent Test**: Give only the main page to a TPM who has not seen it. They can name the phases
in order, their lengths, and who accepts the output of each.

**Acceptance Scenarios**:

1. **Given** a first-time reader, **When** they read the main page, **Then** they can tell what
   happens in each phase, for how long, and who owns it.
2. **Given** the diagram, the role table and the text, **When** they are compared, **Then** phase
   names, lengths and order are the same.
3. **Given** any phase, **When** the reader looks for AI's part in it, **Then** they find what AI
   drafts and which person accepts it.

---

### User Story 2 - Turn a bet into a sprint with AI (Priority: P2)

After a bet is approved, the TPM and Dev Lead use AI to draft the sprint: the specification, the plan
and the task list. They review each draft before the next step starts.

**Why this priority**: This is the main change from the original toolbox.

**Independent Test**: Take the sample bet in the guide, follow the steps, and end with a reviewed
specification, plan and task list.

**Acceptance Scenarios**:

1. **Given** an approved bet, **When** the TPM follows the steps, **Then** they get a specification,
   a plan and a task list that trace back to the bet.
2. **Given** a draft that goes beyond the bet, **When** it is reviewed, **Then** the guide tells the
   reviewer to cut it or take it back to shaping.
3. **Given** a task list that does not fit two weeks, **When** it is reviewed, **Then** the guide
   tells the team to reduce scope, not extend the sprint.

---

### User Story 3 - Choose the right tool for the work (Priority: P3)

A TPM wants to know what Claude, spec-kit, caveman and ponytail do, when each one helps, and when to
leave it out.

**Why this priority**: The process works without this page, but readers need it to get started.

**Independent Test**: Give a reader five common TPM tasks. Using only the tools page, they pick a
suitable tool, or none, for each.

**Acceptance Scenarios**:

1. **Given** a named tool, **When** the reader opens its entry, **Then** they find the problem it
   solves, when to use it, when not to, and a working example.
2. **Given** a team that uses a different AI assistant, **When** they read the process, **Then** they
   can still follow the phases.

---

### User Story 4 - See where the process came from (Priority: P4)

A reader of the original toolbox wants to find the old text and understand what changed and why.

**Why this priority**: It keeps the author's earlier work and gives context, but is not needed to
apply the guide.

**Independent Test**: Starting at the main page, reach the original text, its audit and a summary of
the changes.

**Acceptance Scenarios**:

1. **Given** the main page, **When** the reader follows the history link, **Then** they find the
   original text, the audit and the reasons for the main changes.

### Edge Cases

- The customer does not allow AI tools on their material: the guide states how to run the phases
  without them.
- AI output is wrong but looks convincing: each review step lists what the reviewer checks.
- The customer cannot attend the bet: no sprint starts without an approved bet.
- Shaping is not ready when the build ends: the team does not fill the gap with unshaped work.
- A technology is unknown to the team: a spike takes place before that work is bet on.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The guide MUST define the phases Game Plan, Spike, Shape, Bet, Build Sprint and
  Refresh, each with inputs, steps, outputs, owner and exit condition.
- **FR-002**: The guide MUST define a three-week cycle: two weeks of Build Sprint with the next Shape
  in parallel, then one week shared by Bet and Refresh.
- **FR-003**: The guide MUST show the participation of Customer, TPM, Dev Lead, Dev and SME in every
  phase, and MUST NOT mark a role as full time in two phases that run at the same time.
- **FR-004**: The guide MUST state, for each phase, what AI drafts and which person accepts it.
- **FR-005**: The guide MUST describe how to turn an approved bet into a specification, a plan and a
  task list with AI, with a review by a named role after each one.
- **FR-006**: The guide MUST include one fictional bet worked through to a task list.
- **FR-007**: The guide MUST have the customer see and accept delivered work in every cycle.
- **FR-008**: The guide MUST explain how the TPM's own work changes, covering what to hand to AI, what
  to review and what to keep doing personally.
- **FR-009**: The guide MUST describe Claude, spec-kit, caveman and ponytail, each with its purpose,
  when to use it, when not to use it and one example.
- **FR-010**: The guide MUST tell readers to confirm customer permission before sharing project
  material with an AI tool, and what never to share.
- **FR-011**: The guide MUST include a diagram that matches the text and is readable on light and
  dark backgrounds.
- **FR-012**: The original toolbox text and its diagram MUST stay available from `history.md`, with a
  summary of what changed and why.
- **FR-013**: The new content MUST NOT repeat the problems listed in the `history.md` audit.
- **FR-014**: The guide MUST credit Shape Up, the Microsoft engineering playbook and Agile with
  working links.
- **FR-015**: The guide MUST show one real use of the process, with what went wrong, who decided and what it does not
  prove. Each claim MUST link to its evidence. (Added 2026-12-29)

### Key Entities

- **Phase**: A step in the process, with a length, owner, inputs, outputs and exit condition.
- **Role**: A person or group taking part, with a level of participation per phase.
- **Bet**: A shaped piece of work the customer and team agreed to deliver in one Build Sprint.
- **Sprint package**: The reviewed specification, plan and task list drafted from one bet.
- **Tool entry**: A description of one tool and its limits.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A first-time reader can read the main page in 10 minutes or less (at most 2,000 words).
- **SC-002**: After one reading, a TPM can name all six phases, the cycle length and the person who
  accepts each output.
- **SC-003**: A reader can take the sample bet to a reviewed task list in under 2 hours.
- **SC-004**: 100% of phases have an owner, an exit condition and a named person who accepts AI drafts.
- **SC-005**: There are zero broken links, and zero differences in phase names, lengths or roles
  between text, table and diagram.
- **SC-006**: All 10 audit findings are fixed or marked as no longer relevant with a reason.

## Assumptions

- Readers are TPMs on customer projects with a small development team. They know basic Agile terms.
- The guide is written in English, like the original.
- The three-week cycle is a starting proposal by the author, not a measured result. The guide says so.
- Game Plan and the first Spike happen once, before the first cycle. The length of the Game Plan
  depends on the project. The Spike runs from the Game Plan until the first Build Sprint, so the Devs
  learn the technology before they build. Later spikes happen during Refresh.
- The first Shape happens before the first Bet and has the same two-week limit.
- The deliverable is documentation. No application, automation or new AI skill is included.
- Readers have their own access to the tools. Pricing and account setup are out of scope.
