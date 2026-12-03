# Data Model: Post-AI TPM Guide

These are the facts the guide must state. Once `README.md` is written, it becomes their source.

## Phase

| Phase | Length | Owner | Input | Output | Exit condition |
| --- | --- | --- | --- | --- | --- |
| Game Plan | Set per project, once | TPM | Customer request | High-level design and goals | Customer approves it |
| Spike | From Game Plan until the first Build Sprint | Dev Lead | Technology in the Game Plan, technical unknowns | Findings, Devs who have used the technology | Each unknown is answered or becomes a stated risk, and the Devs have tried the technology |
| Shape | 2 weeks | TPM | Game Plan, earlier feedback | Pitches: problem, outline, risks, reason | Each pitch can explain why it matters |
| Bet | 1 week, shared with Refresh | TPM | Pitches | Approved bet and sprint package | Customer approves the bet, and reviewers accept the package |
| Build Sprint | 2 weeks | Dev Lead | Sprint package | Working increment | Customer has seen the work and accepted or rejected it |
| Refresh | 1 week, shared with Bet | Dev Lead | Increment, feedback | Fixes, lessons, small spikes | Lessons are recorded and the team is ready |

Rules:

- The first Shape runs before the first Bet. Later ones run alongside a Build Sprint.
- Answers that a bet depends on come before that Bet.
- A spike during Refresh is part of Refresh. Work that depends on it waits for a later Bet.
- If no bet is approved, no Build Sprint starts.

## Role participation

F = full time, P = part time, S = support, - = not involved.

| Phase | Customer | TPM | Dev Lead | Dev | SME |
| --- | :---: | :---: | :---: | :---: | :---: |
| Game Plan | P | F | F | S | S |
| Spike | - | S | S | F | S |
| Shape | P | F | F | - | S |
| Bet | F | F | F | P | - |
| Build Sprint | P | S | S | F | S |
| Refresh | P | P | P | F | S |

Rule: no role is F in two phases that run together (Spike with Game Plan, first Shape
and first Bet; Shape with Build Sprint; Bet with Refresh).

## AI draft and acceptance

| Phase | AI drafts | Accepted by |
| --- | --- | --- |
| Game Plan | Design options, risks, open questions | TPM and Dev Lead, then Customer |
| Spike | Experiments, summary of findings | Dev Lead |
| Shape | Pitch drafts, challenges to assumptions | TPM |
| Bet | Comparison of pitches, then the sprint package | Customer for the bet. TPM for the spec. Dev Lead for plan and tasks |
| Build Sprint | Code, tests, status summaries | Dev Lead for code, TPM for status, Customer for the result |
| Refresh | Themes from feedback, cleanup proposals | Dev Lead |

## Sprint package

One approved bet has one package: specification, plan and task list.

States: `bet approved` → `spec accepted` → `plan accepted` → `tasks accepted` → `ready to build`.

- Content that does not trace to the bet is removed or returned to Shape.
- Work that does not fit two weeks is cut. The sprint is not extended.

## Tool entry

Fields: name, problem it solves, when to use it, when not to use it, example, version checked, source.
