# Post-AI TPM Toolbox Constitution

## Core Principles

### I. People Decide, AI Drafts

- Every AI-assisted step MUST name the person who reviews and accepts its output.
- Scope, bets, customer commitments and acceptance of delivered work MUST be decided by people.
- The guide MUST NOT describe an AI tool as accountable for an outcome.

Rationale: AI makes drafts cheap. It does not carry the relationship with the customer or the
responsibility for a commitment.

### II. One Source per Fact

- Each phase length, role assignment and phase definition MUST be defined in one place. Other
  places MUST link to it or agree with it.
- Diagrams MUST match the text and MUST be editable as text in the repository.

Rationale: the audit in `history.md` found the original diagram, table and text contradicting each
other.

### III. Every Practice Is Usable

- Each phase MUST state its inputs, steps, outputs, owner and exit condition.
- Each AI-assisted step MUST show a prompt or command that a reader can run or adapt.
- Claims about time saved or quality gained MUST cite a source or be marked as opinion.

Rationale: the original describes ideas well but leaves the reader to work out how to apply them.

### IV. Tools Serve the Process

- The process MUST make sense without naming a product. Tool-specific instructions MUST be
  separable from phase definitions.
- Each named tool MUST state the problem it solves, when to use it and when not to use it.
- Tool commands MUST be checked against the installed version or official documentation.

Rationale: tools change faster than the way teams agree on and deliver work.

### V. Short and Plain

- Content MUST use short sentences and define a technical term at first use.
- A new page, template or role MUST serve a need that existing content cannot cover.

Rationale: a guide that nobody finishes reading changes nothing.

### VI. Docker, Not Local Installs

- Every tool that the guide, the kit or this repository's checks need MUST run in a container. Steps
  MUST NOT ask anyone to install it on their own machine. Docker, Git, an editor and a browser are the
  only exceptions.
- Container files MUST pin the version of each tool they install, and MUST NOT contain credentials.
- A container MUST get only the project folder and its own storage. It MUST NOT get the home folder, host
  credentials or the Docker socket.
- A tool that cannot run in a container needs a stated reason in the plan, approved by the repository
  owner.

Rationale: everyone gets the same versions, a tool is easy to remove, and an AI assistant sees one project
instead of the whole machine.

## Content Constraints

- Content is Markdown that renders on GitHub without a build step.
- Examples MUST NOT contain customer data, credentials or personal information.
- Guidance that sends project material to an AI tool MUST tell the reader to confirm that the
  customer agreement allows it.
- Ideas taken from Shape Up, the Microsoft engineering playbook or other sources MUST be credited
  with a link.

## Review Workflow

- Changes follow the Spec Kit order: specify, plan, tasks, implement. Typo and link fixes are
  exempt.
- Before merge, a person MUST read the full change, links MUST resolve, and commands MUST have been
  checked.
- Phase names, lengths and roles MUST be compared across text, tables and diagrams.

## Governance

This constitution takes precedence over other practices in this repository. The repository owner
approves amendments, which are made by changing this file with a stated reason.

Versions follow semantic versioning: MAJOR for removed or redefined principles, MINOR for new
principles or sections, PATCH for clarifications. Every plan MUST include a Constitution Check, and
any violation MUST be justified in the plan or removed.

**Version**: 1.1.0 | **Ratified**: 2026-12-03 | **Last Amended**: 2026-12-03
