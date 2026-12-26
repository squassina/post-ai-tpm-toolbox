# Data Model: AI Developer Agents in the Build Sprint

## Sprint board (`tpm/sprints/YYYY-MM-DD.md`)

One file for each Build Sprint, named after its first day. Made from `starter/tpm/templates/sprint-board.md`, by people.

| Field | Rule |
| --- | --- |
| Header | As in every phase document. The Dev Lead accepts the limits and the split |
| Limits | "May do without asking" and "Must not do" are the same as in `docs/build-with-agents.md`. `check.py` compares them |
| Task | A number from the accepted task list. The text is not copied |
| Worker | One person or one agent |
| Responsible Dev | Exactly one person, as a role such as "Dev 1" |
| Status | To do, In progress, Waiting for review, Returned, Stopped, Accepted |
| Result | Where to see the work, or why it was returned or stopped |

## Status changes

```mermaid
stateDiagram-v2
    [*] --> todo
    todo --> progress: worker starts
    progress --> review: worker finishes
    review --> accepted: person merges
    review --> returned: person finds a problem
    returned --> progress: worker continues
    progress --> stopped: outside the limits, or failed twice
    returned --> stopped: failed twice
    stopped --> todo: person takes or rewrites the task
    accepted --> [*]
    todo: To do
    progress: In progress
    review: Waiting for review
    returned: Returned
    stopped: Stopped
    accepted: Accepted (people only)
```
