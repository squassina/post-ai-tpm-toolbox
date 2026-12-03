# History

This page explains how the toolbox became the [current guide](README.md). It also keeps the audit and
the full text of the first version.

## What changed and why

| Original | Now | Why |
| --- | --- | --- |
| Shape and Build Sprints take 6 weeks. Bet and Refresh take 2 | 2 weeks, then 1 week | AI can shorten drafting and building, so the team can ask the customer more often. This is a proposal, not a measured result |
| People write the plan and the tasks | AI drafts the specification, plan and tasks from an approved bet. A named person accepts each one | Drafts are quick to make, but someone must still answer for them |
| The customer is not listed in Build Sprints or Refresh | The customer sees the work and accepts or rejects it in every Build Sprint, and takes part in Refresh | Problems show up within one cycle |
| Devs are full time in Bet and Refresh, which run together | Devs are part time in Bet and full time in Refresh | Nobody can be full time in both |
| Spikes have no row in the role table and no clear end | The Spike has its own roles and runs until the first Build Sprint | Devs learn the technology before they build with it |
| One page that explains the ideas | A main guide, a [sprint page](docs/sprint-with-ai.md) and a [tools page](docs/tools.md) | The process stays the same when the tools change |

The six phases, the roles, and the rule that the Dev Lead is a peer and not a manager come from the
original.

## What happened to the audit findings

The numbers match the audit below.

| Finding | Result |
| --- | --- |
| 1. Dead sprint link | Fixed. The new guide does not use it. It stays in the original text below |
| 2. Wrong phase name in the diagram | Fixed. The new diagram is text inside `README.md`, so there is no export to go stale |
| 3. Devs booked twice | Fixed in the role table in `README.md` |
| 4. Spikes missing from the table and links | Fixed. Spike has its own section, table row and link, and there is one Build Sprint phase |
| 5. Phase lengths missing from the text | Fixed in "The cycle" in `README.md` |
| 6. Hidden copies and a wrong arrow | No longer relevant. The old diagram is kept only as part of the original |
| 7. No customer role in reviews | Fixed. Customer review ends every Build Sprint |
| 8. Spec Kit not set up | Fixed. The project rules are written, and this guide was planned with Spec Kit |
| 9. Diagram hard to read in dark mode | Fixed by design. The new diagram sets no colors, so GitHub can match it to the theme |
| 10. Spelling mistakes | No longer relevant. The text was rewritten, and the original is kept as it was |

## 2026-12-03: audit of the original TPM Toolbox

Audit of the pre-AI toolbox at commit `b342ea8`. Line numbers refer to that commit.
The post-AI toolbox evolves from this version.

**What this repo does:** It is a document, not a program. The README describes a way to run customer projects that mixes Shape Up, the Microsoft engineering playbook and Agile, with one diagram. There is also an uncommitted Spec Kit install (a tool that helps AI agents write specs). Load assumed: a few people reading it on GitHub.

### Must fix

1. **The sprint link is dead** (`README.md:87`, `README.md:131`)
   - **What this is:** Two links to the playbook page "Structure of a Sprint".
   - **Problem:** The page returns 404 (not found). The other links all work.
   - **Fix:** Point both to `https://microsoft.github.io/code-with-engineering-playbook/the-first-week-of-an-ise-project/`. It is the closest live page found, not a confirmed replacement, so read it first.
   - **If we skip it:** Readers cannot see the sprint structure the build phase is based on.

2. **The diagram shows the wrong phase name** (`assets/tpm-toolbox.svg`)
   - **What this is:** The picture in the README, exported from `assets/tpm-toolbox.drawio`.
   - **Problem:** The box between the two Build Sprints says "Spike". The source file and the README say "Refresh".
   - **Fix:** Export the SVG again from the `.drawio` file, after fixing 6.
   - **If we skip it:** Readers look for "Refresh" in the picture and do not find it.

### Should fix

3. **Developers are booked twice in the same two weeks** (`README.md:65-67`)
   - **What this is:** The table of who works in each phase.
   - **Problem:** The diagram puts Bet and Refresh in the same two weeks. The table marks Dev as full time in both.
   - **Fix:** Change Dev in the Bet row from `F` to `P`, if Refresh is their main work then.
   - **If we skip it:** Anyone planning staff from this table needs twice the developers, or loses the slow-down period.

4. **Spikes are missing from the table and the link list** (`README.md:61-67`, `README.md:79-87`)
   - **What this is:** A spike is a short period to learn and test a technology. It is one of the six phases.
   - **Problem:** It has no table row, and its link sits under Refresh. "Build" and "Build Sprints" are also listed as two separate phases.
   - **Fix:** Add a Spike row, give Spike its own link entry, and merge the two Build entries.
   - **If we skip it:** Nobody can tell who does the spikes, or if SMEs help.

5. **The text never gives the phase lengths** (`README.md:111`, `README.md:135`)
   - **What this is:** The text says 'We have a "time-boxed" build phase, remember?'. A time box is a fixed length of time.
   - **Problem:** Nothing earlier mentions it. "6 weeks" and "2 weeks" appear only in the picture.
   - **Fix:** Add the lengths to the phase list at lines 34-41: Shape and Build Sprints 6 weeks, Bet and Refresh 2 weeks.
   - **If we skip it:** Readers miss a core rule, and people using screen readers never get it.

6. **The diagram source has hidden copies and a wrong arrow** (`assets/tpm-toolbox.drawio:37`, `:43`, `:49`, `:52`)
   - **What this is:** The editable diagram.
   - **Problem:** A second "Bet" (id 20) and a second "Shape" (id 21) sit exactly on top of the first ones. Move one and its copy stays behind. Also, the Refresh arrow starts at Shape, but line 150 says Refresh follows Build Sprints.
   - **Fix:** Delete box 20. Start arrow 28 from box 13 and arrow 31 from box 18, then delete box 21.
   - **If we skip it:** The next edit breaks the picture, and the flow contradicts the text.

7. **The customer has no role when work is reviewed** (`README.md:41`, `README.md:66-67`)
   - **What this is:** Refresh is where you "review what's delivered".
   - **Problem:** Only Dev is listed there, and the customer is also absent from Build Sprints. Yet line 157 says everyone takes part end to end.
   - **Fix:** Mark Customer and TPM as `P` in Refresh, or say where the customer sees the result.
   - **If we skip it:** A team following the table can build for six weeks with no planned customer feedback.

### Nice to have

8. **Spec Kit is installed but not set up** (`.specify/`, `.claude/skills/speckit-*`)
   - **What this is:** About 5,400 lines of tool files, installed on 2026-12-03 and not committed.
   - **Problem:** `.specify/memory/constitution.md`, the project rules file, is still the blank template. A `git add .` would commit all of it.
   - **Fix:** If you plan to use it, run `/speckit-constitution` first. If not, delete `.specify/` and the `speckit-*` skill folders.
   - **If we skip it:** A small document repo carries a large unused tool.

9. **Parts of the diagram vanish in dark mode** (`assets/tpm-toolbox.svg`)
   - **What this is:** The SVG has black lines and no background.
   - **Problem:** On a dark page, the title, week labels and arrows are black on near-black. The boxes are fine because they are white.
   - **Fix:** Turn off "Transparent Background" when exporting for 2.
   - **If we skip it:** Dark-mode readers lose the arrows and the phase lengths.

10. **Spelling mistakes** (`README.md`)
    - **What this is:** Small errors in the main text.
    - **Problem:** "in any means" (14), "felling" (15), "programing" (92), "we will" without a capital (106), "planing" (132), "some ours" (134), "restart the circle" (150).
    - **Fix:** "by any means", "feeling", "programming", "We will", "planning", "some hours", "restart the cycle".
    - **If we skip it:** The document looks less careful than the ideas in it.

**Verdict:** Good base, no code risk. Fix 1 first, then 6 and 2 together.

**Lean:** -5,400 lines possible if Spec Kit is not used, plus 6 in the diagram source. -0 dependencies.

**Not checked:** The Spec Kit scripts and skills were not reviewed line by line. They match their install hashes, so they are unmodified, and the shell scripts pass a syntax check. The README was not viewed on GitHub itself; the dark mode finding comes from the SVG colors.

## Original TPM Toolbox

### tpm-toolbox

#### Introduction

This repository describes a proposal process for a project delivery.

After delivering a number of engagements, and studying about different approaches,
I compiled a proposal that unites what is best, IMHO, from each one and created
this document.

It's basically the Shape Up toolbox, with added process from the CSE Code With PlayBook
and Agile.

It's not, in any means, finished and polished to be directly applied anywhere, but
may give some light on how to improve the felling that the project is evolving and
providing value to the customer.

Further documentation you may want to read:

[Code With Engineering PlayBook](https://microsoft.github.io/code-with-engineering-playbook/)  
[Agile](https://agilemanifesto.org/)  
[Shape Up](https://basecamp.com/shapeup)  

#### The TPM Toolbox

Here's where I started mixing everything, and creating a foundation about how one
could deliver an engagement where we have well defined goals and not only sprints
that will, eventually, deliver what was requested by the customer in the first place.

![TPM Toolbox diagram](./assets/tpm-toolbox.svg)

The boxes can be described as:

- Game Plan: create a high level architecture and design, including technologies,
  languages and products to complete engagement objective
- Shape: from the game plan break the work to be done in the build sprints.
- Bet: decide what will be built
- Spike: based on what is being planned to be delivered, prepare the team to use
  the tech - cloud services, programming language, data bases, infrastructure, etc..
- Build Sprints: time for the team to implement what was defined in the shape phase
- Refresh: review what's delivered and prepare for the next build sprint

Teams:

- Customer: is any individual - person, area, organization - that has a need that
  would be solved when we deliver this solution
- TPM: or Technical Project Manager, is the person responsible for the communication
with the customer and the dev crew. The TPM will challenge the Dev Lead with questions
about the design and process regarding the solution the dev crew will build
- Dev Lead: a Senior developer acting as the technical advocate during the shape
phase. Their position is not to be the manager of the team, but a peer that the
team has confidence in and are open to discuss various approaches. From what I
noticed, when the manager is the Dev Lead, the team tends to simply accept what
is being proposed, without further discussion, if the proposal comes from a peer,
the discussions are much richer
- SME: or Subject Matter Expert, is the person that has deep knowledge in a given
technology that will help the dev crew unblock the issues we are facing

The matrix below provides a view where each role applies:

| Phase | Customer | TPM | Dev Lead | Dev | SME |
| --- | :---: | :---: | :---: | :---: | :---: |
| Game Plan | P | F | F | F | S |
| Shape | P | F | F | | S |
| Bet | F | F | F | F | |
| Build Sprints | | S | S | F | S |
| Refresh | | | | F | |

> **F**: Full time  
> **P**: Part time  
> **S**: Support  

#### The proposal

Each phase is well defined in their respective documentation, so I'm focusing more on how I would use it in an engagement.

The phase-to-document is as follows:

- Game Plan: [High Level / Game Plan Design Recipe](https://microsoft.github.io/code-with-engineering-playbook/design/design-reviews/recipes/high-level-design-recipe/)  
- Shape: [Shape Up Part 1: Shaping](https://basecamp.com/shapeup/1.1-chapter-02)  
- Bet: [Shape Up Part 2: Betting](https://basecamp.com/shapeup/2.1-chapter-07)  
- Build [Shape Up Part 3: Building](https://basecamp.com/shapeup/3.1-chapter-10)  
- Refresh:
  - [Shape Up Cool-down
](https://basecamp.com/shapeup/2.2-chapter-08#cool-down)  
  - [Technical Spike](https://microsoft.github.io/code-with-engineering-playbook/design/design-reviews/recipes/technical-spike/)  
- Build Sprints: [Structure of a Sprint](https://microsoft.github.io/code-with-engineering-playbook/SPRINT-STRUCTURE/)  

The initiator is the customer, that comes with a `request`. We analyze the `request`
and create a `Game Plan` from it. The development of the `Game Plan` would take
some time, but as we refine it we know the high level architecture, the technology,
the infrastructure we would need to support the solution, the programing language,
the database, and so on. So the dev crew can start their `spikes`, where we will
go deeper in the area we will focus in the project, but learning and experimenting
with the technology.

By the time the `Game Plan` is approved, and while the dev crew are doing the `spikes`,
the TPM, the Dev Lead and the customer, start thinking about how we want to deliver.
From the `Game Plan` we have a macro view of the engagement until the final product
is delivered, but what's in between? So we start to `Shape` the project.

***"Shaping is creative and integrative. It requires combining interface ideas with
technical possibilities with business priorities."***

We will **not** review the architecture and we will **not** define how the team will
deliver. we will **not** create mockups, as this may lead to biased opinions. It's
about going deeper on what we have in the `Game Plan`, but it's not the final definition.
We will start breaking the project, describing the problem and outlining a solution,
reviewing the risks, and discussing *why* we want that part implemented. Also, remember
we can build-up the pieces of the solution, so we don't need to build everything
just yet. We have a "time-boxed" build phase, remember?

With the `shape` complete, when we are able to answer the *why's* to ourselves,
we will start the `bet`. In the `bet` phase we will agree on what we will deliver.
This involves the customer, as the most interested party, but the dev crews as well.
The team will discuss and give weights on what is to be delivered, not based on
effort we will spend, but the value added to the final solution. We also invite
the dev crew so we can have the ideas clear to everyone. If we feel one idea isn't
clear, and need more discussion, this is the time.

It's possible that not all the ideas proposed in the `shape` phase are accepted,
or pass the `bet` phase, there is always a possibility we propose that idea again,
if we refine and re-shape it, unless we find the idea not to be really important,
and we could move on to other.

***"...ideas are cheap. They come up all the time and accumulate into big piles.
Really important ideas will come back to you."***

Now we defined what we will build, we enter the `build sprints` phase. This is when
the dev crew will self organize to deliver what was agreed. In the Engineering PlayBook
we have a definition of a [sprint structure](https://microsoft.github.io/code-with-engineering-playbook/SPRINT-STRUCTURE/).
If we use only this, we can spend a long time planing and a short time coding -
just think about working with teams spread over different timezones and we *waste*
some ours waiting on others to wake up after a well deserved night of sleep. So,
using a longer time box we can, proportionally, give more time to code. We'll have
the tasks written in the board, and we have the daily scrum so we can check on each
other, but that won't take long. And we will focus on what really matters in the
end.

Notice that we won't have the sprint planning, as this was done in the `bet` phase,
nor would we have a backlog refinement as there is no backlog. There are only the
`user stories` and the related `tasks` to deliver what was decided in the `bet`
phase. This was thought so the developers don’t need to worry about the next `shape`
and its `build sprints`. When we finish the `build sprints` phase we would have
delivered value to the solution.

***"When you make a bet, you honor it. We do not allow the team to be interrupted
or pulled away to do other things."***

When we completed the `build sprints` phase we restart the circle, with a `refresh`
phase that will work as a slow down period, when the team can prepare for the next
phase.

In this process we tried to be as inclusive as possible, giving voice to every participant
of the engagement, at the same time that we allowed them to focus where they provide
the most value, being in the definition of the scope, being in the creation of the
solution, but we participate in the end-to-end. Creating the blocks that we will
stack until we have the final solution implemented.
