# Sprint board: [first day of the sprint]

- **Status**: Draft
- **Must be accepted by**: Dev Lead
- **Accepted by**:
- **Sources**: [path of the accepted task list]

People only: the status change to `Accepted`, and the roles and dates in "Accepted by".

The Dev Lead accepts the limits, and who does each task. After that, people keep "Status" and "Result" up to date. Only a
new worker, responsible Dev or limit needs a new acceptance.

## Limits for agents

An agent is an AI assistant that does a whole development task by itself.

- **May do without asking**: work on its own branch, run tests, open a pull request.
- **Must not do**: merge, release, change the main branch, change its own permissions, use real credentials or customer data.
- **Agent tasks that may wait for review at the same time**: [number]
- **More limits for this sprint**: [for example, folders that agents must not change]

## Tasks

Use the task numbers from the accepted list, and do not copy the text. The worker is a person or an agent. The responsible
Dev is always one person. Use roles, such as "Dev 1", not names.

| Task | Worker | Responsible Dev | Status | Result |
| --- | --- | --- | --- | --- |
| [T001] | [Dev 1 or Agent A] | [Dev 1] | To do | |

**Status** is one of these:

- **To do**: nobody has started.
- **In progress**: the worker is on it.
- **Waiting for review**: the worker finished, and a person must check it.
- **Returned**: the review found a problem, and the worker continues.
- **Stopped**: the agent must not continue. A person takes the task or rewrites it.
- **Accepted (people only)**: a person checked the result and merged it. Only these tasks are done.

**Result** says where to see the work, such as a pull request, or why the task was returned or stopped.
