# Tools and data rules

The [process](../README.md) works with any AI assistant, or with none. This page covers four tools I
use with it, when each one helps, and what you may share with them.

## Which tool for which job

| You want to | Use |
| --- | --- |
| Draft a pitch, summarize feedback or compare documents | Claude |
| Turn an approved bet into a specification, plan and tasks | spec-kit |
| Get short answers while you work | caveman |
| Keep AI-written code small, or find problems in a codebase | ponytail |
| Negotiate scope, give bad news or make a commitment | No tool. Talk to the person |

Start with Claude alone. Add another tool when you have the problem it solves.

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
- **Checked with**: Claude Code 2.1.335
- **Source**: [documentation](https://code.claude.com/docs/en/overview)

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
- **Checked with**: spec-kit 1.4.7
- **Source**: [repository](https://github.com/github/spec-kit)

## caveman

A Claude Code add-on that makes answers short and puts the answer first.

- **Problem it solves**: long answers hide the part you need.
- **Use it when**: you ask many quick questions and read the answers yourself.
- **Do not use it when**: you write for a customer, or someone needs the full reasoning. Once
  installed, it is on in every session, so turn it off first.
- **Example**: install it, then switch it on and off in Claude Code:

  ```text
  /plugin marketplace add JuliusBrussee/caveman
  /plugin install caveman@caveman
  /caveman
  stop caveman
  ```

- **Data**: its documentation says the skill itself sends nothing, except `/caveman-compress`, which
  sends the chosen file to your AI provider. Its separate command-line tool sends usage statistics
  unless you turn them off, and its optional Auto and Cloud services send more. You do not need any of
  those for short answers.
- **Good to know**: its author reports only a small median saving over simply asking the AI to be
  concise. Try that first.
- **Checked with**: caveman 4.2.0
- **Source**: [repository](https://github.com/JuliusBrussee/caveman)

## ponytail

A Claude Code add-on that pushes AI toward the smallest change that fully works. It can also review a
change or a whole project.

- **Problem it solves**: AI writes code easily, including code nobody needs. Someone has to maintain it.
- **Use it when**: the Devs build with AI, or you want a plain-language list of problems before a Game
  Plan or a Refresh.
- **Do not use it when**: you need a formal security or compliance review. It does not replace one.
- **Example**: install it, then audit the project in Claude Code:

  ```text
  /plugin marketplace add DietrichGebert/ponytail
  /plugin install ponytail@ponytail
  /ponytail-audit
  ```

  The audit changes no files. You can read a real result in [history.md](../history.md), where it
  found ten problems in the first version of this toolbox. Turn the add-on off with `stop ponytail`.
- **Data**: by default, its task statistics stay on your machine. If someone sets a webhook (a web
  address that receives data), they are sent there after every turn. Task names are included unless
  turned off, and a name can be the first thing you typed.
- **Checked with**: ponytail 5.3.3
- **Source**: [repository](https://github.com/DietrichGebert/ponytail)

## Keeping this page current

Tools change faster than the process. When you update one, run its example again, reread its data
policy, and change the version here.
