[English](sprint-with-ai.md) · [Português (Brasil)](sprint-with-ai.pt-BR.md)

# From bet to sprint with AI

This page shows how the TPM and the Dev Lead turn an approved bet into a **sprint package**: a
specification, a plan and a task list. AI drafts each part, and a person accepts it before the next
part starts.

It happens on days 3-5 of the [Bet](../README.md#bet) week. Phases and roles are defined in the
[main guide](../README.md).

## Before you start

- The customer has approved the bet. If you use the [starter kit](setup.md), this is the "Decision" part
  of the file in `tpm/bets/`, together with the chosen pitch.
- The customer agreement allows you to share the bet with your AI tool.
- The project has [spec-kit](https://github.com/github/spec-kit), a tool that guides an AI assistant
  from a description to a task list. Follow its own instructions to install it.

No spec-kit? Use [the plain prompt](#without-spec-kit).

## The steps

Type each command in Claude Code. Do not start a step until the one before it is accepted.

| Step | Command | You get | Accepted by |
| --- | --- | --- | --- |
| 1. Describe the bet | `/speckit-specify` and the bet | `spec.md`: what to build and why | TPM, after the customer confirms the scope |
| 2. Close open questions | `/speckit-clarify` | Questions, with your answers added to `spec.md` | TPM |
| 3. Plan the solution | `/speckit-plan` and the technology to use | `plan.md`: how to build it | Dev Lead |
| 4. Split the work | `/speckit-tasks` | `tasks.md`: the ordered task list | Dev Lead, with the Devs |
| 5. Check consistency | `/speckit-analyze` | A report. It changes no files | Dev Lead |

The commands below were checked with spec-kit CLI 1.4.7. The latest release is v1.5.1; this workflow has not been re-tested against it.

### What to check

1. **Specification**: every requirement traces to a sentence in the bet. The "do not" list is intact.
   The customer recognizes their problem.
2. **Questions**: the answers come from someone who knows. If only the customer knows, ask them.
3. **Plan**: it fits the existing system, adds nothing the bet does not need, and uses what the Spike
   taught you.
4. **Tasks**: every requirement has a task, every task has a requirement, and the Devs believe the
   list fits two weeks. Use their judgment, not an AI estimate.
5. **Report**: each finding is fixed, or the Dev Lead can say why it is safe to leave.

### When a check fails

- **The draft goes beyond the bet.** Remove the extra part. If it is a good idea, take it back to
  [Shape](../README.md#shape).
- **The work does not fit two weeks.** Cut scope, starting with the lowest-priority story. Do not
  extend the sprint. If the cut changes what the customer gets, ask them first.
- **A later step shows that an earlier one is wrong.** Fix the earlier document, then update what was
  built on it.

When all five steps are accepted, the package is ready to build. If AI agents will do some of the tasks, see
[Build with AI developer agents](build-with-agents.md).

## Example: a tool library

The library, its data and the review comments are made up. Claude drafted the documents by following
the instructions of the five commands in an empty test project.

### The bet

> **Problem:** Members of a tool library forget to return tools. Volunteers look up late loans and
> phone members one by one.
>
> **Outline:** Email members two days before a tool is due. Give volunteers one list of late tools.
>
> **Risks:** Some members have no email address. A member could get the same reminder twice.
>
> **Why it matters:** Late tools are the main reason other members cannot borrow what they need.
>
> **Limit:** One two-week Build Sprint. No text messages, fines or reservations.

### 1. Specification

The first draft had three user stories. This is from the third:

> **User Story 3 - Change the reminder timing (Priority: P3)**
>
> A volunteer changes how many days before the due date the reminder is sent.

**Review by the TPM:** The bet says two days. Nobody asked for a setting. *Story and requirement
removed, and the setting listed as out of scope.*

Two of the requirements that stayed:

> - **FR-002**: The system MUST send at most one reminder per loan.
> - **FR-005**: The system MUST retry a failed email on the next daily run until the due date.

### 2. Questions

> - Q: How should members without an email address be reminded? → A: Show them on the volunteers' list
>   two days before the tool is due, so a volunteer can phone.

**Review by the TPM:** This covers the first risk in the bet. *Accepted, and added as FR-006.*

### 3. Plan

> **Structure Decision**: Add to the existing application. A separate reminder service would need its
> own deployment for one daily job.

**Review by the Dev Lead:** Small, and adds no new dependency. *Accepted.*

### 4. Tasks

The list after all corrections, shortened here by leaving out headings and file paths:

> - T001 Add the `reminder_sent_at` column to loans
> - T002 Write tests for due, already reminded, returned and failed-email loans
> - T003 Add the query for loans due within two days with no reminder sent
> - T004 Write the daily job that sends the email and records it
> - T005 Document the daily cron entry
> - T006 Write tests for late, on-time and no-email loans
> - T007 Add the query for late loans and loans to call about
> - T008 Build the list page, for signed-in volunteers only
> - T009 Try both stories with a copy of the library's data

**Review by the Dev Lead and Devs:** It fits two weeks. If it stops fitting, the list page goes first,
because the reminders solve most of the problem. *Accepted.*

### 5. Consistency

The check found two problems:

| Problem | Fix |
| --- | --- |
| T003 first said "due in **exactly** two days". If an email failed, the loan would be due in one day on the next run and never be retried. That breaks FR-005. | T003 now says "**within** two days" |
| T008 limits the list to signed-in volunteers, but no requirement said so. The list shows phone numbers. | Added as FR-007 |

**Review by the Dev Lead:** Both fixed. *The package is ready to build.*

The first problem is why the reviews matter. Each document looked right alone. The mistake only showed
when they were compared.

## Without spec-kit

Use this prompt with any AI assistant. It keeps the same order and the same reviews.

```text
Here is a bet our customer approved: [paste the bet]

Help us prepare a two-week sprint in four steps. Stop after each step and wait for me to accept it.

1. Specification: user stories in priority order, testable requirements, and what is out of scope.
   Link each requirement to a sentence in the bet. List open questions instead of guessing.
2. Plan: the simplest way to build it in our existing system: [describe the system]
3. Tasks: an ordered list. Name the requirement each task serves.
4. Check: list contradictions, requirements without a task and tasks without a requirement.

Do not add anything the bet does not ask for.
```

Save each accepted answer in the project, so the Devs and the next review use the same version.
