[English](README.md) · [Português (Brasil)](README.pt-BR.md)

# Post-AI TPM Toolbox

[![Check](https://github.com/squassina/post-ai-tpm-toolbox/actions/workflows/check.yml/badge.svg)](https://github.com/squassina/post-ai-tpm-toolbox/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**AI drafts, people decide.** A way to deliver customer projects when drafts are cheap and agreement is not.

AI makes drafts cheap: a design option, a specification or a task list can be ready for review soon after you ask.
Deciding what is worth building, and agreeing on it with the customer, is still work for people. This guide helps
Technical Project Managers (TPMs) with a small development team run projects on that split:

- **[The cycle](#the-cycle)**: six phases, each with an owner, an exit condition and a prompt.
- **[A starter kit](docs/setup.md)**: templates and commands that wait until you confirm the customer allows AI.
- **[A case study](docs/case-study.md)**: what broke when I built this toolbox by its own rule, and what I decided.

The process mixes ideas from three sources:

- [Shape Up](https://basecamp.com/shapeup): shaping, betting and fixed time with flexible scope.
- [Microsoft's engineering playbook](https://microsoft.github.io/code-with-engineering-playbook/):
  game plans (high-level designs) and spikes (short experiments).
- [The Agile Manifesto](https://agilemanifesto.org/): working closely with the customer and adapting
  to change.

The three-week cycle is my proposal, and what I say about saving time with AI is my opinion. Neither is
a measured result. Try the process, then adjust it to your project.

## Install the commands

Run this in your project folder. It needs Node.js 22.20 or later:

```bash
npx skills add squassina/post-ai-tpm-toolbox --skill 'tpm-*'
```

Then open your AI assistant there and type `/tpm-setup`. It adds the templates, data rules and approval settings that
the other commands need. For the details, or to set up without Node.js, see [Set up a project](docs/setup.md).

## The cycle

```mermaid
flowchart TB
    subgraph start["Once, at the start"]
        GP["Game Plan"] --> S1["First Shape<br/>2 weeks"]
        S1 --> B1["First Bet<br/>1 week"]
        SP["Spike<br/>from the Game Plan<br/>to the first Build Sprint"] -->|answers| B1
    end
    subgraph cycle["Repeats every three weeks"]
        BS["Build Sprint<br/>weeks 1-2"] --> R["Refresh<br/>week 3"]
        SH["Shape<br/>weeks 1-2"] --> B["Bet<br/>week 3"]
    end
    B1 --> BS
    SP -->|team is ready| BS
    B1 --> SH
    B -->|next cycle| BS
    R -->|feedback| SH
```

**At the start**, the length of the Game Plan depends on the project. The first Shape takes two weeks
and the first Bet takes one. The Spike starts during the Game Plan and runs until the first Build
Sprint, so the Devs learn the technology before they build with it.

**Then the three-week cycle repeats:**

- **Weeks 1-2:** the Devs build what was agreed in the last Bet. At the same time, the TPM, the Dev
  Lead and the customer shape what could come next.
- **Week 3, days 1-2:** the customer and the team agree on the next bet.
- **Week 3, days 3-5:** AI drafts the sprint package from that bet, and people review it.
- **All of week 3:** the Devs refresh. They fix, learn and prepare.

A **bet** is a piece of work that the customer and the team agree to deliver in one Build Sprint. The
**sprint package** is its specification, plan and task list.

## Who takes part

- **Customer**: the person, area or organization with the need. They approve bets and accept the
  result.
- **TPM**: connects the customer and the team, and challenges the design and the process with
  questions.
- **Dev Lead**: a senior developer and the team's technical voice. They are a peer, not the team's
  manager, because people question a peer's ideas more openly.
- **Dev**: builds and tests the solution.
- **SME** (Subject Matter Expert): knows one technology deeply and helps when the team is stuck.

| Phase | Customer | TPM | Dev Lead | Dev | SME |
| --- | :---: | :---: | :---: | :---: | :---: |
| Game Plan | P | F | F | S | S |
| Spike | - | S | P | F | S |
| Shape | P | F | P | - | S |
| Bet | P | F | F | P | - |
| Build Sprint | P | S | P | F | S |
| Refresh | P | P | P | F | S |

**F**: full time. **P**: part time. **S**: support when asked. **-**: not involved.

Nobody is full time in two phases that run together.

## The phases

Each phase ends with a prompt you can adapt to any AI assistant. Give the assistant the phase's
inputs along with the prompt. First, confirm that your customer agreement allows you to share project
material with it. See [Tools and data rules](docs/tools.md) for what never to share and which tools
can help. To start with ready-made templates and commands, see [Set up a project](docs/setup.md).

### Game Plan

Agree on the goal and the high-level design. See the playbook's
[design recipe](https://microsoft.github.io/code-with-engineering-playbook/design/design-reviews/recipes/high-level-design-recipe/).

- **Inputs**: the customer's request.
- **Steps**: clarify the goal and its limits, compare design options, choose one, and list what is
  still unknown.
- **Outputs**: high-level design and goals.
- **Owner**: TPM.
- **Done when**: the customer approves it.
- **AI drafts**: design options, risks and open questions.
- **Accepted by**: TPM and Dev Lead, then the customer.

> Read this customer request. Give me three design options with the main trade-off of each, the top
> risks, and the questions we must ask the customer. Mark every assumption you make.

### Spike

Learn the technology and answer open questions before the Build Sprint starts. See the playbook's
[technical spike](https://microsoft.github.io/code-with-engineering-playbook/design/design-reviews/recipes/technical-spike/).

- **Inputs**: the technology in the Game Plan and the technical unknowns.
- **Steps**: let the Devs practice with the technology, turn each unknown into a question, run the
  smallest experiment that answers it, and write down the answer. Answers that a bet depends on come
  before that Bet.
- **Outputs**: findings, and Devs who have used the technology.
- **Owner**: Dev Lead.
- **Done when**: each unknown is answered or becomes a stated risk, and the Devs have tried the
  technology they will build with.
- **AI drafts**: experiments and a summary of the findings.
- **Accepted by**: Dev Lead.

> We need to know whether [technology] can do [need]. Propose the smallest experiment that would
> prove it cannot. List what to measure and what result means "no".

### Shape

Turn a need into a **pitch**: the problem, an outline of a solution, the risks, and the reason it
matters. Leave out detailed designs and tasks. See
[Shaping](https://basecamp.com/shapeup/1.1-chapter-02).

- **Inputs**: the Game Plan and feedback from earlier cycles.
- **Steps**: describe the problem, outline a solution that fits two weeks, look for risks, and cut
  what is not needed.
- **Outputs**: pitches.
- **Owner**: TPM.
- **Done when**: each pitch can explain why it matters.
- **AI drafts**: pitches and challenges to your assumptions.
- **Accepted by**: TPM.

> Act as a skeptical customer. Read this pitch and tell me which part does not solve the stated
> problem, what could take longer than two weeks, and what we could remove.

### Bet

Decide what to build next by its value to the customer, not by the effort. See
[Betting](https://basecamp.com/shapeup/2.1-chapter-07).

- **Inputs**: pitches.
- **Steps**: compare the pitches, agree on one bet, draft the sprint package, and review each part
  before drafting the next.
- **Outputs**: an approved bet and its sprint package.
- **Owner**: TPM.
- **Done when**: the customer approves the bet, and the reviewers accept the package.
- **AI drafts**: a comparison of the pitches, then the specification, plan and task list.
- **Accepted by**: the customer for the bet, the TPM for the specification, and the Dev Lead for the
  plan and tasks.

> Compare these pitches by customer value, risk and what we learn. Do not choose one. Show what we
> give up with each choice.

For the steps and a worked example, see [From bet to sprint with AI](docs/sprint-with-ai.md).

A pitch that loses is not put in a backlog. If it matters, someone will bring it back.

### Build Sprint

Deliver the bet, without interruptions. See [Building](https://basecamp.com/shapeup/3.1-chapter-10).

- **Inputs**: the sprint package.
- **Steps**: the Devs organize the work, build and test in small pieces, check in daily, and show the
  result to the customer before the sprint ends.
- **Outputs**: a working increment, meaning a usable piece of the solution.
- **Owner**: Dev Lead.
- **Done when**: the customer has seen the work and accepted or rejected it.
- **AI drafts**: code, tests and status summaries.
- **Accepted by**: the Dev Lead for code, the TPM for status, and the customer for the result.

> Compare the finished work with the specification. List what is done, what is missing and what was
> added without being asked for. Point to the evidence for each item.

AI agents can do some of the tasks beside the Devs. Each agent task has one responsible Dev, and a person reviews and merges
every change. See [Build with AI developer agents](docs/build-with-agents.md).

### Refresh

Slow down, repair and learn. See
[Cool-down](https://basecamp.com/shapeup/2.2-chapter-08#cool-down).

- **Inputs**: the increment and the customer's feedback.
- **Steps**: fix what needs fixing, discuss what to change, and run small spikes for later work.
- **Outputs**: fixes, lessons and answers from small spikes.
- **Owner**: Dev Lead.
- **Done when**: the lessons are recorded and the team is ready for the next sprint.
- **AI drafts**: themes from the feedback and proposals for cleanup.
- **Accepted by**: Dev Lead.

> Group this feedback into themes. For each one, quote the comments behind it and suggest one change
> we could try in the next cycle.

## How the TPM's work changes

You spend less time producing documents and more time checking them and talking to people.

| Hand to AI | Review yourself | Keep doing personally |
| --- | --- | --- |
| First drafts of pitches, specifications and status reports | Does it match what the customer asked for? | Building trust with the customer |
| Summaries of notes and feedback | Is anything invented, missing or out of date? | Negotiating scope and saying no |
| Lists of risks and open questions | Which of these matter on this project? | Noticing when someone is worried or stuck |
| Comparing a result with its specification | Is the evidence real? | Making commitments and answering for them |

A polished draft is not a correct one. Before you accept a draft:

1. Trace each important claim to its source.
2. Ask what is missing, not only what is wrong.
3. Cut everything nobody asked for.
4. Be ready to answer for it yourself. If you are not, it is not ready.

## When things do not go to plan

- **The customer does not allow AI on their material.** Run the same phases and have people write the
  drafts. Owners, reviews and exit conditions stay the same. Expect to fit less into each bet.
- **A draft is wrong but convincing.** Use the four checks above. If an error gets through, correct
  the draft it came from, then everything built on it.
- **The customer cannot attend the Bet.** Move the meeting. Without an approved bet, no Build Sprint
  starts.
- **Shaping is not ready when the build ends.** Do not fill the gap with unshaped work. Bet on
  something smaller that is ready, or extend the Refresh.
- **The team does not know a technology.** Run a spike first. Work that depends on the answer waits
  for a later Bet.
- **The work does not fit two weeks.** Cut scope. Do not extend the sprint.

## Where this came from

This guide grew out of my first TPM Toolbox, written before AI tools were part of the work. See
[History](history.md) for the original text, its audit, and what changed and why.
