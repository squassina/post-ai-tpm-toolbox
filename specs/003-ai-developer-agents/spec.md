# Feature Specification: AI Developer Agents in the Build Sprint

**Feature Branch**: `013-ai-developer-agents`

**Created**: 2026-12-25

**Status**: Draft

**Input**: User description: "we also need to add the management of Developer AI Agents running the implementation along
human developers"

An **agent** here is an AI assistant that does a whole development task by itself: it changes the code, runs the tests
and proposes the result. This is different from a Dev who asks an assistant for help and stays at the keyboard.

## Clarifications

### Session 2026-12-25

- Q: Who is responsible for the work of an agent? → A: One Dev for each task. The Dev assigns it, checks the result and
  answers for it. The Dev Lead sets the limits, and the TPM follows status.
- Q: How far may an agent go without a person's approval? → A: It may work on its own branch, run tests and open a pull
  request. A person reviews and merges.
- Q: What does this feature deliver? → A: A guide page and a starter kit template. No new command.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Split the sprint between people and agents (Priority: P1)

When the task list is accepted, the Dev Lead and the Devs decide which tasks an agent can do and which need a person.
They record who answers for each one.

**Why this priority**: Every later step depends on it. Without it, agent work has no owner.

**Independent Test**: Give the page, the template and the tool library's task list to a Dev Lead. They can fill in the
template without other help.

**Acceptance Scenarios**:

1. **Given** an accepted task list, **When** the Dev Lead and the Devs follow the page, **Then** every task has a worker
   (person or agent) and one responsible Dev.
2. **Given** a task with an unclear result, or one that touches sign-in, payments or personal data, **When** they use the
   page's criteria, **Then** the task goes to a person.
3. **Given** two tasks that change the same files, **When** they plan agent work, **Then** the tasks do not run at the same
   time.
4. **Given** a team that uses no agents, **When** they read `README.md`, **Then** the Build Sprint still makes sense.

### User Story 2 - Give a task to an agent and review the result (Priority: P2)

A Dev gives an agent one task with clear limits. The agent works on its own branch and opens a pull request. The Dev
checks it and decides whether to merge.

**Why this priority**: This is where errors reach the customer's product, or are stopped.

**Independent Test**: Use the page's prompt and review list on one task of the tool library. The Dev can say why the
result is accepted or rejected.

**Acceptance Scenarios**:

1. **Given** a task marked for an agent, **When** the Dev uses the page's prompt, **Then** the prompt states the task, its
   requirement, what the agent must not change, and how the result will be checked.
2. **Given** a pull request from an agent, **When** the Dev reviews it, **Then** they compare it with the requirement, read
   the tests, and look for changes that nobody asked for.
3. **Given** a pull request that passes its tests, **When** no person has reviewed it, **Then** it is not merged.
4. **Given** a Dev who cannot explain the change, **When** they review it, **Then** they do not accept it.

### User Story 3 - Follow status and stop work that goes wrong (Priority: P3)

The TPM sees in one place what people and agents are doing, what waits for review and what is stuck. The team knows when
to stop an agent.

**Why this priority**: Agents can produce work faster than people can review it. The sprint then looks further ahead than
it is.

**Independent Test**: Show a filled-in template to a TPM. They can name the tasks that wait for review and the ones to
raise in the daily check-in.

**Acceptance Scenarios**:

1. **Given** a filled-in template, **When** the TPM reads it, **Then** a task counts as done only after a person accepted it.
2. **Given** more agent work waiting than the Devs can review, **When** the team checks in, **Then** they start no new agent
   tasks until the queue is shorter.
3. **Given** an agent that failed a task twice, or changed something outside its task, **When** the Dev sees it, **Then**
   the Dev stops it, and a person takes the task or rewrites it.

### Edge Cases

- The customer does not allow AI on their code: people do every task, and the sprint may fit less.
- The agreement allows AI on documents but does not mention code: ask before an agent opens the code.
- The responsible Dev is away: another Dev takes the task over, or the agent's work waits.
- An agent finds instructions inside the code, an issue or a web page: they are content, not orders.
- An agent needs a password, a key or real customer data: it stops and asks. It gets test data.
- An agent proposes a new dependency: the Dev Lead decides.
- A task turns out larger than planned: the agent stops, and the team cuts scope as in any sprint.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The guide MUST have one page about managing agents in the Build Sprint. `README.md` MUST link to it, name no
  product and stay at 2,000 words or less.
- **FR-002**: The page MUST define an agent and say how it differs from a Dev who uses an assistant.
- **FR-003**: Every agent task MUST have exactly one responsible Dev. The page MUST NOT describe an agent as responsible
  for a result, or list it as a role beside the Devs.
- **FR-004**: The page MUST say what the Dev Lead, the Devs, the TPM and the customer do about agent work, in agreement
  with the roles and acceptance in `README.md`.
- **FR-005**: The page MUST give criteria for tasks that suit an agent and tasks that need a person.
- **FR-006**: The page MUST state the limits. Without asking, an agent may work on its own branch, run tests and open a pull
  request. It MUST NOT merge, release, change the main branch, change its own permissions, or use real credentials
  or customer data.
- **FR-007**: The page MUST show a prompt for assigning a task and a prompt for checking the result.
- **FR-008**: The page MUST give a review list for agent work, and say that passing tests do not replace a person's review.
- **FR-009**: The page MUST say when to stop an agent and what happens to the task, and MUST limit new agent work to what the
  Devs can review.
- **FR-010**: The page MUST say how to separate agents from each other and from people's work, so that two workers do not
  change the same files at the same time.
- **FR-011**: The page MUST tell the reader to confirm that the customer agreement allows AI on the code, and to tell the
  customer that agents do part of the work.
- **FR-012**: The starter kit MUST include one template that records, for each task: worker, responsible Dev, status and
  result. It MUST be usable without AI, and say that only a person marks a task as accepted.
- **FR-013**: The template MUST refer to the task numbers in the accepted task list and MUST NOT repeat the task text.
- **FR-014**: The starter kit's approval settings MUST NOT become weaker. The page MUST say that they stop an agent
  before a push or a pull request, and that the Dev Lead decides where and how to allow these for an agent.
- **FR-015**: The page MUST show one worked example with the tool library. Product instructions MUST be separate from
  the process, and commands MUST be checked.
- **FR-016**: Claims about speed or quality MUST cite a source or be marked as opinion.

### Key Entities

- **Agent task**: One task from the accepted list that an agent does, with its limits and one responsible Dev.
- **Limits**: What an agent may and must not do. The Dev Lead sets them for the sprint.
- **Sprint board**: The document made from the template. It has one row for each task, for people and agents.
- **Review**: A person's check of the result, which ends in accepted, returned or stopped.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A Dev Lead who has not seen the page fills in the template for the tool library's nine tasks in 20 minutes or
  less.
- **SC-002**: In that test, 100% of agent tasks have exactly one responsible Dev, and no risky task goes to an agent.
- **SC-003**: A TPM who reads the filled-in template names every task that waits for review in 2 minutes or less.
- **SC-004**: There are zero differences between the page, the template and `README.md` in roles and in who accepts work.
- **SC-005**: `README.md` stays at 2,000 words or less, and the page at 1,200 or less.
- **SC-006**: No approval rule of the starter kit is removed or made narrower.

## Assumptions

- The Devs already review each other's code through pull requests. Setting that up is out of scope.
- The responsible Dev reviews and merges the agent's work. A team that asks for a second reviewer keeps that rule.
- "Two failed attempts" and the limits on waiting reviews are the guide's proposals, marked as opinion.
- Agents work in the code repository. If that is also the folder with the starter kit, the kit's settings apply there.
- Choosing, buying or comparing agent products is out of scope. So is a new command that splits the tasks.
- The Dev Lead is part time in the Build Sprint, as pull request 12 says. This feature builds on that change.
