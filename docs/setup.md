[English](setup.md) · [Português (Brasil)](setup.pt-BR.md)

# Set up a project

The [starter kit](../starter) is a folder you copy for each customer project. It has templates for the
phase documents, commands that draft them, and safe default settings. The [main guide](../README.md)
explains the phases.

You need Git, a Claude account and [Claude Code](https://code.claude.com/docs/en/setup) 2.1.277 or later.

Without AI, copy only `starter/tpm/templates/` and fill in the templates yourself.

## From an empty folder to a first draft

1. Confirm that the customer agreement allows AI. See the [data rules](tools.md#data-rules).
2. Create a new folder for each customer, in one of two ways.

   **With Node.js 22.20 or later**, install the commands, start Claude Code and type `/tpm-setup`. It copies the rest of
   the kit, replaces no file, and asks which [extra skills](tools.md#extra-skills) you want. Then restart Claude Code, so that it loads the settings:

   ```bash
   mkdir my-project && cd my-project && git init
   npx skills add squassina/post-ai-tpm-toolbox --skill 'tpm-*' -a claude-code
   claude
   ```

   The installer sends anonymous usage data. To stop that, put `DISABLE_TELEMETRY=1` in front of `npx`. Keep the `--skill`
   part, or it offers only the tools that this repository uses for itself.

   **Without Node.js**, use the script. It copies the kit and makes the first Git commit:

   ```bash
   git clone https://github.com/squassina/post-ai-tpm-toolbox
   post-ai-tpm-toolbox/new-project.sh my-project
   cd my-project
   ```

3. Fill in "Project facts" in `AGENTS.md`. The commands stop until the agreement line says "yes".
4. Save the customer's request as `request.md`. To practice, use this made-up one:

   ```text
   We lend tools to 400 members. Members forget to return them, so others cannot borrow them.
   Volunteers spend most of Saturday morning phoning people. We cannot replace our loan system
   this year, and some members have no email address.
   ```

5. Start Claude Code with `claude`. Read the trust question, and choose "Yes" if you agree. Then type:

   ```text
   /tpm-game-plan request.md
   ```

6. Review `tpm/game-plan.md`. Correct it, choose an option with the people named in it, then change the
   status to `Accepted` and add their roles and the date. AI does not do this step.

## The commands

| Phase | Command | It drafts |
| --- | --- | --- |
| Once, at the start | `/tpm-setup` | Nothing. It adds the kit's files to the folder |
| After a call | `/tpm-notes call.txt` | Notes with quotes |
| Game Plan | `/tpm-game-plan request.md` | Three design options, risks and open questions |
| Shape | `/tpm-shape` and the need | One pitch |
| Bet | `/tpm-bet` | A comparison of the accepted pitches |
| Refresh | `/tpm-refresh feedback.md` | Themes with quotes, and changes to try |

For a Spike, fill in `tpm/templates/spike.md`. After the Bet, see [From bet to sprint](sprint-with-ai.md).
For the Build Sprint, `tpm/templates/sprint-board.md` shows who does each task, also when
[AI agents](build-with-agents.md) do some of them.

### Notes from a call

1. Ask every participant to agree before you record. If anyone refuses, do not use the transcript.
2. Save it as `call.txt` in the project folder, then run `/tpm-notes call.txt`. It asks whether
   everyone agreed before it opens the file.
3. Review and accept the notes in `tpm/notes/`. The other commands can then use them.

## Good to know

- **The settings are a safety net, not a wall.** They stop Claude's file tools from opening common credential
  files, and ask you before it sends, shares or creates things in the tools they list. A script can still read
  any file that you can, so keep secrets out of the folder.
- **All your projects share** one sign-in, your personal settings and add-ons, and one place for session history,
  which can contain customer material. Claude can also reach your other project folders. If a customer needs real
  separation, use another user account on your computer, or another computer. When a project ends, run
  `claude purge .` in its folder to delete its history from your machine.
- **An existing `CLAUDE.md` or `CLAUDE.local.md`** in the project folder stops Claude Code from loading `AGENTS.md`.
  Add the line `@AGENTS.md` to your `CLAUDE.md`.

## Connections

Optional. Read [what each one can see and send](tools.md#connections) first.

- **Fathom, Google Drive, Gmail and Google Calendar**: connect or disconnect them at
  `claude.ai/customize/connectors`, then restart Claude Code. `/mcp` turns one off for this project only.
- **GitHub Issues**: create a
  [fine-grained token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
  for this repository only, with "Issues: read and write". Run this in the project folder, paste the token and press
  Enter:

  ```bash
  bash -c 'read -rsp "Token: " T && claude mcp add --transport http github https://api.githubcopilot.com/mcp/ --header "Authorization: Bearer $T"'
  ```

  To remove it, run `claude mcp remove github`. Delete the token on GitHub.
