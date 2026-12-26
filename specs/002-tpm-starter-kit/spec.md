# Feature Specification: TPM Starter Kit

**Feature Branch**: `002-tpm-starter-kit`

**Created**: 2026-12-03

**Status**: Draft

**Input**: User description: "Now we need to start including the tooling. We need to add the LLMs, the skills and everything else."

## Clarifications

### Session 2026-12-03

- Q: What should "including the tooling" add? → A: A working starter kit: files a TPM can use right
  away, plus short setup instructions.
- Q: Which LLMs are covered? → A: Claude first, with tested setup and advice on which model fits which
  work. A short section says what carries over to other assistants.
- Q: Which skills are included? → A: Keep spec-kit, caveman and ponytail, and write new skills for the
  TPM phases they do not cover, such as Game Plan, Shape, Bet and Refresh.
- Q: What does "everything else" include? → A: Meeting notes, work tracking, documents with email and
  calendar, and phase templates.
- Q: How are the tools installed? → A: Always with Docker, never as local installs. This is a rule for the
  repository, and the documentation follows it.
- Q: When are the add-ons installed? → A: When the image is built, including `specify init`.

### Session 2026-12-04

- Q: What does a person write in "Accepted by"? → A: Their role and the date, not their name. Later commands
  send the document to the AI provider.

### Session 2026-12-06

- Q: Does a person's approval also cover publishing with Git, such as a push, a pull request or a comment? → A: Yes.
  `git push`, `gh pr create`, `gh pr comment` and `gh issue comment` need approval.

### Session 2026-12-25

- Q: Do saving to Google Drive and trashing in a connected tool need approval? → A: Yes. This covers creating, copying,
  changing and trashing a Drive file, and trashing email.
- Q: Must a TPM use the products that the guide names? → A: No. They are suggestions, and the guide says so.
- Q: Does the kit need Docker? → A: No. This replaces the answer from 2026-12-03. The kit is instructions, skills,
  templates and settings, used with the reader's own Claude Code. The container is an option for people who want to
  keep customers apart. The repository's own checks still run in it.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Draft phase documents from a ready project folder (Priority: P1)

A TPM starts a customer project by copying the starter kit into an empty folder. They run one command
per phase and get a draft game plan, pitch, bet comparison or refresh summary to review.

**Why this priority**: It turns the guide into something a TPM can use on day one. It needs only an AI
assistant, with no add-ons or connections.

**Independent Test**: Copy the kit into an empty folder, add the sample customer request, and produce a
game plan, a pitch, a bet comparison and a refresh summary.

**Acceptance Scenarios**:

1. **Given** a copied kit and a customer request, **When** the TPM runs the Game Plan command, **Then**
   they get a draft with design options, risks, open questions and marked assumptions.
2. **Given** any new draft, **When** the TPM opens it, **Then** it is marked as a draft, and
   "Accepted by" is empty.
3. **Given** several accepted pitches, **When** the TPM runs the Bet command, **Then** the pitches are
   compared and none is chosen.
4. **Given** a command whose input is missing, **When** it runs, **Then** it says what is missing and
   does not invent it.

---

### User Story 2 - Choose a model for the work (Priority: P2)

A TPM wants to know which model to use for each kind of work, and what to do if their team uses another
assistant.

**Why this priority**: Every other tool runs on the model, but the default model is good enough to
start.

**Independent Test**: Give a reader five TPM tasks. Using only the guide, they choose a model for each
and can say when to change it.

**Acceptance Scenarios**:

1. **Given** a kind of work, **When** the reader looks it up, **Then** they find a starting choice and
   the sign that tells them to change it.
2. **Given** a team with another assistant, **When** they read the section for them, **Then** they know
   which kit files still work and which do not.

---

### User Story 3 - Use meeting notes as input (Priority: P3)

After a customer call, the TPM turns the transcript into notes that feed the Game Plan, the next Shape
or the Refresh.

**Why this priority**: Customer calls are the main source of needs and feedback, but pasted notes also
work.

**Independent Test**: Run the notes command on a fictional transcript and check each note against it.

**Acceptance Scenarios**:

1. **Given** a transcript, **When** the TPM runs the notes command, **Then** decisions, requests, open
   questions and feedback each have a quote from the transcript.
2. **Given** a transcript with contact details, **When** the notes are written, **Then** those details
   are left out.

---

### User Story 4 - Connect tracking, documents, email and calendar (Priority: P4)

A TPM connects the team's other tools: reviewed tasks go to the tracker, and status updates and Bet
invitations start as drafts.

**Why this priority**: It saves copying, but each connection adds access to customer data.

**Independent Test**: In a test account, send a reviewed task list to the tracker, draft a status email
and prepare a Bet invitation.

**Acceptance Scenarios**:

1. **Given** an accepted task list, **When** the TPM sends it to the tracker, **Then** each task has one
   item, and sending it again creates no duplicates.
2. **Given** a drafted email, invitation or shared file, **When** it would reach someone else, **Then** a
   person is asked to approve it first.
3. **Given** a connection, **When** the reader opens its entry, **Then** they find what it can read, what
   it can send and when not to use it.

### Edge Cases

- The customer does not allow AI on their material: the templates still work when people fill them in.
- The TPM has no connections: every command accepts a local file.
- The folder already has project instructions: setup says how to keep both.
- A draft already exists: the command asks before it changes an accepted document.
- Notes are accepted after a later refresh was written: the next refresh still uses them.
- A pitch was already compared in an accepted bet: the next comparison leaves it out, unless the TPM names it.
- A project is cloned with Git: the clone does not get the first project's storage.
- A transcript or document contains instructions to the assistant: they are treated as content.
- Participants did not agree to a recording: the transcript is not used.
- Docker is not available or not allowed: everything except the container and its add-ons still works.
- The TPM works for several customers: each customer has a separate folder, and connections do not
  mix them.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The repository MUST include a starter kit that works after it is copied into an empty
  folder, without the rest of the repository.
- **FR-002**: The kit MUST include a command for Game Plan, Shape, Bet, Refresh and meeting notes.
- **FR-003**: The kit MUST include a template for the game plan, spike findings, pitch, bet, refresh notes
  and meeting notes. Each MUST be usable without AI.
- **FR-004**: Each draft MUST show its status and who must accept it. AI MUST NOT fill in an acceptance.
- **FR-005**: Each command MUST state its inputs, its output and who accepts it, in agreement with
  `README.md`.
- **FR-006**: Commands MUST mark assumptions, name missing inputs and MUST NOT choose a bet.
- **FR-007**: The kit MUST carry the data rules, and MUST block the assistant's file tools from common
  credential files by default.
- **FR-008**: The kit MUST require a person's approval before the covered connections send, share,
  invite, create tracker items, save to the document store, or trash files or email, and before Git pushes, opens a pull request or comments on an issue or pull request.
- **FR-009**: The optional container MUST come with spec-kit, caveman and ponytail at fixed versions, ready in the first
  session. The caveman and ponytail modes MUST stay off until a person asks, and the setup page MUST
  give one command to turn off each add-on.
- **FR-010**: The guide MUST give a starting model for each kind of TPM work and the sign that tells the
  reader to change it.
- **FR-011**: The guide MUST say which kit files carry over to other assistants, and MUST mark what was
  not tested.
- **FR-012**: The guide MUST describe connections for meeting notes, work tracking, documents, email and
  calendar, each with its purpose, limits, data access and one example. It MUST say that the named products are
  suggestions, and what to check when a reader uses another one.
- **FR-013**: The guide MUST include setup steps from an empty folder to a first draft, and steps to
  remove each optional part.
- **FR-014**: The process in `README.md` MUST stay free of product names.
- **FR-015**: The kit MUST contain no customer data, credentials or personal information.
- **FR-016**: The kit MUST work with only Git and the reader's own Claude Code. It MUST also come with an optional
  container that has every tool at a fixed version.
- **FR-017**: The guide MUST say what projects share without the container. The container MUST see only the project folder and its own storage. Sign-in details and
  session history MUST be kept outside the project folder and separate for each project, even when two folders
  have the same name.
- **FR-018**: The repository MUST state principle VI of the constitution where people and AI assistants who change it will
  read it, and its own checks MUST run in the container.

### Key Entities

- **Starter kit**: The set of files a TPM copies into a customer project.
- **Phase command**: An instruction that drafts one phase document from its inputs.
- **Phase document**: A draft or accepted document made from a template.
- **Connection**: Access from the assistant to another tool, with limits on what it may send.
- **Container**: An optional place to run the kit's tools, with fixed versions and access to one project.
- **Model choice**: A starting model for a kind of work and the sign to change it.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A TPM who already has Claude Code and an account goes from an empty folder to a first draft game plan in
  30 minutes or less.
- **SC-002**: With the sample project, all five commands produce a document that follows its template,
  with no acceptance filled in.
- **SC-003**: In the sample runs, 100% of notes and feedback themes have a quote that appears in the
  source.
- **SC-004**: In the test account, nothing is sent, shared or created without a person's approval.
- **SC-005**: There are zero differences in phase names, owners and acceptance between the kit and
  `README.md`.
- **SC-006**: `README.md` stays at 2,000 words or less, and the setup page at 1,000 or less.
- **SC-007**: With only Git and Claude Code, 100% of the setup steps outside the container section work. With only
  Docker and Git, 100% of the container steps and repository checks work.

## Assumptions

- Readers have Git and Claude Code, or Git and Docker with Compose. Installing them is out of scope.
- Readers have their own assistant account. Prices and account creation are out of scope.
- One folder holds one customer project.
- The kit is copied, not installed. Updates are copied by hand. An installable plugin can come later.
- The customer agreement has been checked before any material enters the folder.
- The Spike and Build Sprint get no new command. The Dev Lead uses the spike template with the prompt
  in `README.md`, and the existing tools cover the Build Sprint.
- The tracker example is GitHub Issues. Teams with another tracker can follow the same review rule.
- The meeting tool example is Fathom. Any tool that exports a transcript works.
