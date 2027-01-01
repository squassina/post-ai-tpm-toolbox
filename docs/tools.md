[English](tools.md) · [Português (Brasil)](tools.pt-BR.md)

# Tools and data rules

The [process](../README.md) works with any AI assistant, or with none. This page covers four tools I
use with it, some optional extra skills, the connections to other services, when each one helps, and what you may share with them.

**These products are suggestions, not requirements.** Apart from the extra skills, they are the ones I use. Use whatever your team and
customer already have, such as another assistant, tracker, email service or meeting recorder. The process, the
templates and the data rules stay the same. If you change one:

- Check what the new tool can read and send, and that the customer agreement allows it.
- Set up its approval questions yourself. The rules in the starter kit work only for the products named here.

For another AI assistant, see [If you use another assistant](#if-you-use-another-assistant).

## Which tool for which job

| You want to | Use |
| --- | --- |
| Draft a pitch, summarize feedback or compare documents | Claude |
| Turn an approved bet into a specification, plan and tasks | spec-kit |
| Get short answers while you work | caveman |
| Keep AI-written code small, or find problems in a codebase | ponytail |
| Ask a customer in writing, test an idea or a pitch, or build a quick prototype | An [extra skill](#extra-skills) |
| Use a call transcript, a shared document, email, a calendar or an issue tracker | A [connection](#connections) |
| Negotiate scope, give bad news or make a commitment | No tool. Talk to the person |

Start with Claude alone. Add another tool when you have the problem it solves.

The starter kit needs only Claude Code. Install the others from the source in each entry if you want them, and check
that source first.

## Data rules

Read these before you share anything.

**Before you start on a project**

1. Confirm that the customer agreement allows AI tools on their material. If it does not say, ask, and
   keep the answer in writing.
2. Tell the customer which tools you use and what you share with them.
3. Check how your account handles data. For Claude Code, training use and storage time depend on the
   plan. See [Data usage](https://code.claude.com/docs/en/data-usage).

**Never share**

- Passwords, keys, tokens or other credentials.
- Personal data, such as names, contact details or health records, unless the agreement clearly allows
  it.
- Material from one customer while you work for another.
- Anything under a confidentiality agreement that does not allow it.

Replace real names and figures with made-up ones when the task does not need them. An assistant that
works in a project folder can read the files in it, so keep sensitive files out of that folder.

**Add-ons can send data too.** Check each one before you install it, and again when you update it. The
entries below say what their documentation states today.

## Claude

Claude is an AI assistant. Claude Code is the version that works inside a project folder.

- **Problem it solves**: first drafts, summaries and comparisons take time you could spend with people.
- **Use it when**: you can check the result against a source you trust.
- **Do not use it when**: nobody has time to review the result, or the data rules do not allow it.
- **Example**: open Claude Code in the project folder and ask:

  ```text
  Read README.md. List every place where the text, the role table and the diagram disagree.
  Quote both sides of each difference. Do not change any file.
  ```

- **Data**: your prompts and the files it reads are sent to the AI provider.
- **Checked with**: Claude Code 2.1.358
- **Source**: [documentation](https://code.claude.com/docs/en/overview)

### Choosing a model

Claude comes in several models. Smaller ones are faster, and larger ones handle harder and less clear work.
Which model fits which TPM task is my opinion, not a measured result.

| Work | Start with | Change when |
| --- | --- | --- |
| Clean up notes, short summaries | `haiku` | It misses points that are in the source: use `sonnet` |
| Pitches, status updates, themes in feedback | `sonnet` | It has the facts and still reasons badly: use `opus` |
| Game plan, comparing pitches, sprint package | `opus` | The work turns out to be routine: use `sonnet` |
| A long, unclear problem that `opus` could not solve | `fable` | The problem is clear again: go back to `opus` |

- **Switch** by typing `/model sonnet` in Claude Code. It also becomes the default for new sessions.
- **When an answer is wrong, check what you gave it first.** A larger model does not fix a missing file or a
  vague request.
- **These names follow the newest version.** Your plan decides which ones you can use, and `fable` can be billed
  separately.
- **Sources**: [model settings](https://code.claude.com/docs/en/model-config) and
  [Anthropic's advice on choosing a model](https://claude.com/blog/claude-model-and-effort-level-in-claude-code)

## spec-kit

A set of commands that guide an AI assistant from a description to a specification, a plan and a task
list.

- **Problem it solves**: long AI chats leave nothing fixed to review. spec-kit leaves files.
- **Use it when**: a bet is approved and you are preparing a Build Sprint.
- **Do not use it when**: the work is a small fix, or the bet is still being discussed. A detailed
  specification makes an undecided idea look decided.
- **Example**: in Claude Code, with a bet ready:

  ```text
  /speckit-specify Email members two days before a borrowed tool is due. No text messages or fines.
  ```

  For all the steps, see [From bet to sprint with AI](sprint-with-ai.md).
- **Data**: it runs through your AI assistant, so the same data goes to the same provider.
- **Checked with**: spec-kit 1.4.7 (CLI). The latest published release checked on 2027-01-01 is v1.5.1 (released 2026-12-15); the workflow shown here has not been re-tested against v1.5.1.
- **Source**: [repository](https://github.com/github/spec-kit)

## caveman

A Claude Code add-on that makes answers short and puts the answer first.

- **Problem it solves**: long answers hide the part you need.
- **Use it when**: you ask many quick questions and read the answers yourself.
- **Do not use it when**: you write for a customer, or someone needs the full reasoning. Once
  installed, it is on in every session.
- **Example**: after you install it, switch it on and off in Claude Code:

  ```text
  /caveman
  stop caveman
  ```

- **Data**: its documentation says the skill itself sends nothing, except `/caveman-compress`, which
  sends the chosen file to your AI provider. Its separate command-line tool sends usage statistics
  unless you turn them off, and its optional Auto and Cloud services send more. You do not need any of
  those for short answers.
- **Good to know**: its author reports only a small median saving over simply asking the AI to be
  concise. Try that first.
- **Checked with**: caveman 5.1.0, its documentation, and installing it and turning it off
- **Source**: [repository](https://github.com/JuliusBrussee/caveman)

## ponytail

A Claude Code add-on that pushes AI toward the smallest change that fully works. It can also review a
change or a whole project.

- **Problem it solves**: AI writes code easily, including code nobody needs. Someone has to maintain it.
- **Use it when**: the Devs build with AI, or you want a plain-language list of problems before a Game
  Plan or a Refresh.
- **Do not use it when**: you need a formal security or compliance review. It does not replace one.
- **Example**: after you install it, audit the project in Claude Code:

  ```text
  /ponytail-audit
  ```

  The audit changes no files. You can read a real result in [history.md](../history.md), where it
  found ten problems in the first version of this toolbox. Turn the add-on off with `stop ponytail`.
- **Data**: by default, its task statistics stay on your machine. If someone sets a webhook (a web
  address that receives data), they are sent there after every turn. Task names are included unless
  turned off, and a name can be the first thing you typed.
- **Checked with**: ponytail 5.3.3
- **Source**: [repository](https://github.com/DietrichGebert/ponytail)

## Extra skills

Four skills by other people that fill gaps in the starter kit. All are optional, and the kit does not include them.
`/tpm-setup` asks which ones you want. To add one later, run its install line in your project folder. It needs Node.js 22.20 or later. For Claude Code, add `-a claude-code` at the end.

**They do not know the kit's rules.** They do not check the agreement line in `AGENTS.md`, use its templates or mark
their output as `Draft`. Check the agreement yourself first, and copy only what you accept into the phase document. The
installer gets the newest version, so read a skill before you install or update it.

### to-questionnaire

- **Problem it solves**: only the customer can answer your open questions, and you cannot meet soon.
- **Use it when**: a Game Plan has open questions for one person.
- **Do not use it when**: the answer needs a negotiation. Talk to the person.
- **Example**: `npx skills add mattpocock/skills --skill to-questionnaire`, then:

  ```text
  /to-questionnaire the open questions in tpm/game-plan.md
  ```

  It writes a file and sends nothing. Use roles instead of names, and read it before you send it.
- **License and source**: MIT, [skill](https://github.com/mattpocock/skills/tree/main/skills/productivity/to-questionnaire)

### grill-me

- **Problem it solves**: a pitch hides assumptions that nobody has said aloud.
- **Use it when**: you have a draft pitch and time to answer several rounds of questions.
- **Do not use it when**: the customer must decide. It recommends an answer to each question, and "yes" accepts it.
- **Example**: `npx skills add mattpocock/skills --skill grill-me grilling`, then the command below. It needs both skills.

  ```text
  /grill-me tpm/pitches/reminders.md
  ```

- **License and source**: MIT, [skill](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me)

### pre-mortem

- **Problem it solves**: a plan looks good because nobody asked how it could fail.
- **Use it when**: you prepare a Bet and want to compare real risks with overblown ones.
- **Do not use it when**: you want a decision. It also assumes a product launch in 14 days, so tell it about your two-week
  Build Sprint instead.
- **Example**: `npx skills add phuryn/pm-skills --skill pre-mortem`, then:

  ```text
  /pre-mortem tpm/pitches/reminders.md. This is a two-week sprint, not a launch. Do not search the web.
  ```

  Without the last sentence it may search the web, which can put customer details in a search.
- **License and source**: MIT, [skill](https://github.com/phuryn/pm-skills/tree/main/pm-execution/skills/pre-mortem)

### prototype

- **Problem it solves**: a discussion cannot settle how something should work or look.
- **Use it when**: the Devs run a Spike with one clear question.
- **Do not use it when**: you need code to keep. It has no tests and little error handling on purpose.
- **Example**: `npx skills add mattpocock/skills --skill prototype`, then:

  ```text
  /prototype Can a volunteer renew a loan in two steps? Use made-up data.
  ```

- **License and source**: MIT, [skill](https://github.com/mattpocock/skills/tree/main/skills/engineering/prototype)

**For all four**

- **Data**: they run through your AI assistant, so the same data goes to the same provider. The installer sends anonymous
  usage data. To stop that, put `DISABLE_TELEMETRY=1` in front of `npx`.
- **Checked with**: the text of each skill, its license and its installation, on 2026-12-25. Not tested on a real task.
- **Remove one**: `npx skills remove prototype`, with the name of the skill.

## Connections

A **connection** lets Claude use another service for you. All of them are optional, because every command also
accepts a local file. [Set up a project](setup.md#connections) shows how to connect and remove each one.

- **They can reach more than one customer.** Fathom and the Google connections see everything your account can
  open, in every project where you use that Claude account. Name the exact meeting, file or customer in each
  request.
- **They need a claude.ai sign-in**, except GitHub. The other four do not load with an API key.
- **What always asks you first in the starter kit**: sending, replying to, forwarding or trashing
  email, creating a mail filter, creating, changing or answering events, and saving, changing, sharing, commenting on,
  asking for access to or trashing a Drive file. On GitHub, every connection action that writes, `git push`, and every
  command of GitHub's `gh` tool, even one that only reads.
- **What has no such rule yet**: drafting or labeling email, marking it as spam, and deleting a draft. Claude Code
  normally asks before these too, but may not in auto mode or after you allow the tool.

### Fathom

- **Problem it solves**: copying a call transcript into the project by hand.
- **Can read**: the recordings, summaries and transcripts that your account can open.
- **Can send**: nothing. It only reads.
- **Do not use it when**: a participant did not agree to the recording, or you already have the transcript as
  a file.
- **Example**: `/tpm-notes the "Tool library kickoff" meeting on 3 December`
- **Checked with**: the documentation on 2026-12-25. Not tested with a real account yet
- **Source**: [documentation](https://developers.fathom.ai/mcp-docs/tools)

### Google Drive

- **Problem it solves**: the customer's documents are in Drive, and so is the place to share accepted ones.
- **Can read**: every file that your account can open.
- **Can send**: new files, and sharing invitations. It can also move or trash files, mostly those it created.
- **Do not use it when**: the folder mixes customers, or the document is still a draft.
- **Example**:

  ```text
  Read only the Drive document "Tool library requirements". List its open questions with quotes.
  ```

- **Checked with**: the documentation, and that each action listed above asks first, on 2026-12-25. The action itself is
  not tested yet
- **Source**: [documentation](https://claude.com/docs/connectors/google/drive)

### Gmail

- **Problem it solves**: writing a status update from documents you already accepted.
- **Can read**: all email in the account.
- **Can send**: new messages, replies and forwards. It can also label or trash email.
- **Do not use it when**: the message gives bad news or makes a commitment. Talk to the person.
- **Example**:

  ```text
  Draft a status email from tpm/refresh/2026-12-18.md for the customer. Save it as a draft. Do not send it.
  ```

- **Checked with**: the documentation, and that each action listed above asks first, on 2026-12-25. The action itself is
  not tested yet
- **Source**: [documentation](https://claude.com/docs/connectors/google/gmail)

### Google Calendar

- **Problem it solves**: preparing the Bet and the sprint review with the right people and text.
- **Can read**: the events, guests and availability in the calendars that your account can open.
- **Can send**: new, changed or deleted events, and answers to invitations. Google can email the guests each
  time.
- **Do not use it when**: the date is not agreed yet. Ask people first.
- **Example**:

  ```text
  Prepare a one-hour event called "Bet" for Tuesday at 10:00, with no guests. Show it to me before you create it.
  ```

- **Checked with**: the documentation, and that each action listed above asks first, on 2026-12-25. The action itself is
  not tested yet
- **Source**: [documentation](https://claude.com/docs/connectors/google/calendar)

### GitHub Issues

- **Problem it solves**: copying an accepted task list into the tracker by hand.
- **Can read**: the issues in the one repository that the token allows.
- **Can send**: new and changed issues and comments, which everyone with access to the repository can see.
- **Do not use it when**: the Dev Lead has not accepted `tasks.md`, or the repository is public and the tasks
  describe customer work.
- **Example**: add the command once with `specify extension add github`. Then, after `/speckit-tasks`, in a project
  whose Git remote is that GitHub repository:

  ```text
  /speckit-github-taskstoissues
  ```

- **From the second sprint on, continue the task numbers.** The command skips a task when an issue, open or closed,
  already has its number, and every new task list starts again at `T001`. If the last issue is `T012`, change the new
  list to start at `T013` before you run the command. Then compare the issues with `tasks.md`.
- **Version check**: the GitHub extension manifest in Spec Kit v1.5.1 declares version 1.0.9. The workflow test below was run with extension 1.0.7 on 2026-12-25; it has not been re-tested with 1.0.9.
- **Test**: in a private test repository on 2026-12-25, the first run created one issue per task, and the second created none.
- **Sources**: [extension](https://github.com/github/spec-kit/tree/v1.4.7/extensions/github) and
  [GitHub's server](https://github.com/github/github-mcp-server)

## If you use another assistant

The process does not depend on Claude. I have not tested the [starter kit](setup.md) with another assistant.
This is what to expect:

| Part of the kit | With another assistant |
| --- | --- |
| Templates in `tpm/templates/` | Work as they are. They are plain text |
| `AGENTS.md` | Some assistants read it. If yours does not, paste it into the chat first |
| Commands in `.claude/skills/` | May work if your assistant supports [Agent Skills](https://agentskills.io). If not, paste the steps |
| `.claude/settings.json` | Does not work. **You lose the blocked files and the approval questions**, so set up the same limits in your assistant |
| spec-kit | Supports other assistants. Its own instructions show how to choose yours |

## Keeping this page current

Tools change faster than the process. When you update one, run its example again, reread its data
policy, and change the version here.
