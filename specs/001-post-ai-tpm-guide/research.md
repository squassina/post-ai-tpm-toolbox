# Research: Post-AI TPM Guide

## Page layout

- **Decision**: Three reader pages: `README.md` (process), `docs/sprint-with-ai.md` (bet to task
  list, with the sample) and `docs/tools.md` (tools and data rules). `history.md` holds the past.
- **Rationale**: Each page serves one user story. The process stays free of tool instructions.
- **Alternatives considered**: One long README breaks the 2,000-word limit. One page per phase
  spreads facts that must agree.

## Diagram

- **Decision**: A Mermaid diagram inside `README.md`.
- **Rationale**: GitHub renders it and adapts it to light and dark themes. It is text, so it has no
  separate export that can go stale. Source:
  [GitHub documentation](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams).
- **Alternatives considered**: draw.io with an SVG export caused audit findings 2, 6 and 9.

## Cycle

- **Decision**: Weeks 1-2 are Build Sprint, with the next Shape in parallel. Week 3 is Bet and
  Refresh. In week 3 the bet is agreed on days 1-2 and the sprint package is drafted and reviewed on
  days 3-5.
- **Rationale**: The owner chose the 2 + 1 length. The split of week 3 is a proposal that gives the
  reviews time before the build starts.
- **Alternatives considered**: 6 + 2 weeks, or a length set per project. The owner chose neither.

## Drafting a sprint

- **Decision**: Use the spec-kit commands below. The review after each step is done by a person.

| Step | Command | Output | Accepted by |
| --- | --- | --- | --- |
| Describe the bet | `/speckit-specify` | `spec.md` | TPM, after the customer confirms scope |
| Close open questions | `/speckit-clarify` | Updated `spec.md` | TPM |
| Plan the solution | `/speckit-plan` | `plan.md` and design notes | Dev Lead |
| Split the work | `/speckit-tasks` | `tasks.md` | Dev Lead, with the Devs |
| Check consistency | `/speckit-analyze` | Report only | Dev Lead |

- **Rationale**: These commands are installed in this repository (spec-kit 1.4.7) and match the
  outputs the spec asks for.
- **Alternatives considered**: Free-form prompts need no setup, but leave no fixed set of files to
  review. They remain the fallback for teams without spec-kit.

## Tools and sources

- **Decision**: Describe only behavior confirmed from the installed version or official source.

| Tool | Version checked | Purpose | Source |
| --- | --- | --- | --- |
| Claude Code | 2.1.335 | AI assistant that reads and edits project files | [Documentation](https://code.claude.com/docs/en/overview) |
| spec-kit | 1.4.7 | Turns a description into spec, plan and tasks | [Repository](https://github.com/github/spec-kit) |
| caveman | 4.2.0 | Makes AI replies shorter | [Repository](https://github.com/JuliusBrussee/caveman) |
| ponytail | 5.3.3 | Pushes AI toward the smallest working change, and audits code | [Repository](https://github.com/DietrichGebert/ponytail) |

- **Rationale**: Tools change quickly, so each entry records the version it was checked against.
- **Alternatives considered**: A wider tool catalog. Nobody asked for it, and it would go stale.

## Original content

- **Decision**: Copy the original README text into `history.md` under its own heading, below the
  audit. Keep `assets/tpm-toolbox.svg` and `assets/tpm-toolbox.drawio` unchanged for it.
- **Rationale**: The original stays readable as it was. Its known faults are listed in the audit.
- **Alternatives considered**: Relying on git history alone hides it from most readers.
