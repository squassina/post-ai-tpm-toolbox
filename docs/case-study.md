[English](case-study.md) · [Português (Brasil)](case-study.pt-BR.md)

# Case study: the toolbox built with its own rule

This toolbox was rewritten in December 2026 with AI, under the rule it teaches: **AI drafts, people decide.** This page
shows what the drafts got wrong, how each problem was found, and what I decided. Every row links to the public record.

**In short:** the drafts looked finished. The serious problems only showed when something was tested or audited. The largest correction was to delete work.

## The starting point

The first toolbox, from 2022, was one page and one diagram. An audit on 2026-12-03 listed
[10 problems](../history.md#2026-12-03-audit-of-the-original-tpm-toolbox). Two matter most to anyone planning a project:

- The staffing table booked the same Devs full time in two phases that ran together.
- The customer had no part in reviewing the work, so a team could build for six weeks without planned feedback.

All 10 are [fixed or no longer relevant](../history.md#what-happened-to-the-audit-findings).

## What went wrong, and what changed

| The draft said | What showed the problem | Decision |
| --- | --- | --- |
| The kit runs in a container | Using it: a 2 GB build and a second sign-in came before the first draft | Remove the container ([8](https://github.com/squassina/post-ai-tpm-toolbox/pull/8)) |
| AI asks before it publishes | A test with real connections: of 19 GitHub tools that write, the rules covered one | Rules by pattern, not by name ([6](https://github.com/squassina/post-ai-tpm-toolbox/pull/6)) |
| The automatic checks protect the safety rules | Deleting a safety rule: the checks still passed | The checks now require the main rules ([9](https://github.com/squassina/post-ai-tpm-toolbox/pull/9)) |
| The next refresh reads all new notes | Reading the command: it skipped notes that were accepted late | Skip only what an accepted document already used ([3](https://github.com/squassina/post-ai-tpm-toolbox/pull/3)) |

## The decision that cost something

Removing the container made the kit easier to start and less safe. Inside it, commands could not reach the sign-ins and
other projects on the computer. Without it, "use only this customer's material" is an instruction, not a barrier.

I chose the simpler kit because it is a set of text files, and none of them uses a container. The
[setup page](setup.md#good-to-know) says what was lost, and what to do when a customer needs real separation. AI can list
options like these. It cannot say which risk is acceptable, or answer for it.

## What I would tell another team

1. **Test the promise, not the document.** The kit promised that AI asks first, and for most GitHub tools it did not.
2. **Expect the first draft to be too big.** It is now cheap to build something nobody needs.
3. **Break a rule on purpose.** A check that has never failed has not been tested.
4. **Write down who decided.** The [design notes](../specs/002-tpm-starter-kit/research.md) record each decision, its reason
   and the options that lost.

## What this does not show

- **No customer and no team.** I played every role, so this tests the rule and the tools, not the three-week cycle.
- **No time saved.** I did not measure any, and I do not claim any.
- **No outside reader yet.** The test with a TPM who has not seen the guide is [still open](../specs/001-post-ai-tpm-guide/tasks.md).

If you try the process on a real project, [tell me what broke](https://github.com/squassina/post-ai-tpm-toolbox/issues).
