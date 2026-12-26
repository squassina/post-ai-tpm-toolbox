# Set up a project

The [starter kit](../starter) is a folder you copy for each customer project. It has templates for the
phase documents, commands that draft them, and safe default settings. The [main guide](../README.md)
explains the phases.

You need Git, a Claude account and [Claude Code](https://code.claude.com/docs/en/setup) 2.1.277 or later. To
separate customers and keep Claude away from your other files, use the [container](#optional-the-container). It
needs Docker instead of Claude Code.

Without AI, copy only `starter/tpm/templates/` and fill in the templates yourself.

## From an empty folder to a first draft

1. Confirm that the customer agreement allows AI. See the [data rules](tools.md#data-rules).
2. Create a new folder for each customer. The script copies the kit and makes the first Git commit:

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
| After a call | `/tpm-notes call.txt` | Notes with quotes |
| Game Plan | `/tpm-game-plan request.md` | Three design options, risks and open questions |
| Shape | `/tpm-shape` and the need | One pitch |
| Bet | `/tpm-bet` | A comparison of the accepted pitches |
| Refresh | `/tpm-refresh feedback.md` | Themes with quotes, and changes to try |

For a Spike, fill in `tpm/templates/spike.md`. After the Bet, see [From bet to sprint](sprint-with-ai.md).

### Notes from a call

1. Ask every participant to agree before you record. If anyone refuses, do not use the transcript.
2. Save it as `call.txt` in the project folder, then run `/tpm-notes call.txt`. It asks whether
   everyone agreed before it opens the file.
3. Review and accept the notes in `tpm/notes/`. The other commands can then use them.

## Good to know

- **The settings are a safety net, not a wall.** They stop Claude's file tools from opening common credential
  files, and ask you before it sends, shares or creates things in the tools they list. A script can still read
  any file that you can, so keep secrets out of the folder.
- **Without the container, all your projects share** one sign-in, your personal settings and add-ons, and one place
  for session history, which can contain customer material. When a project ends, run `claude purge .` in its folder to
  delete its history from your machine.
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

## Optional: the container

A **container** is a separate space with its own tools. It sees this project folder but not your other files, and
each project gets its own sign-in and session history. It also has spec-kit, caveman and ponytail at fixed
versions. See [Tools](tools.md) for what they do.

You need [Docker](https://docs.docker.com/get-started/get-docker/) with Compose. The build takes a few minutes and
about 2 GB:

```bash
docker compose build
docker compose run --rm claude
```

For any other command on this page, put `docker compose run --rm claude` in front of it.

- **Turn off an add-on**: `specify integration uninstall claude`, or
  `claude plugin disable caveman@caveman --scope local`, or the same with `ponytail@ponytail`. Keep the `.specify/`
  folder, or the next start adds the spec-kit commands again.
- **If you clone a project with Git**, create its `.env`. Never copy one from another project, because it names the
  storage:

  ```bash
  echo "STORAGE_NAME=tpm-$(date +%s)" > .env
  echo "HOST_UID=$(id -u)" >> .env
  ```

- **On Linux, "Permission denied" in the project folder** means that `HOST_UID` is missing from `.env`. Add it, run
  `docker compose down -v` and build again.
- **Update**: change the versions, image digest and snapshot dates in `.docker/Dockerfile`, then build again. For
  spec-kit, also run `specify integration upgrade`.
- **Sign out and delete the session history**: `docker compose down -v`. Your project files stay. Add `--rmi local`
  to remove the tools too.
