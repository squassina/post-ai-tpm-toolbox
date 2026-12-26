# Set up a project

The [starter kit](../starter) is a folder you copy for each customer project. It has templates for the
phase documents, commands that draft them, and safe default settings. The [main guide](../README.md)
explains the phases.

You need [Docker](https://docs.docker.com/get-started/get-docker/) with Compose, Git and a Claude account.
Everything else runs in a **container**: a separate space with its own tools, which sees your project folder
but not the rest of your files. Do not install the tools on your machine.

Without AI, copy only `starter/tpm/templates/` and fill in the templates yourself. That needs no Docker.

## From an empty folder to a first draft

1. Confirm that the customer agreement allows AI. See the [data rules](tools.md#data-rules).
2. Create a new folder for each customer. The script copies the kit, writes a `.env` file, makes the first Git
   commit and builds the container. The build takes a few minutes and about 2 GB:

   ```bash
   git clone https://github.com/squassina/post-ai-tpm-toolbox
   post-ai-tpm-toolbox/new-project.sh my-project
   cd my-project
   ```

   The `.env` file gives each project its own sign-in and session history, so never copy it to another project.
   Git leaves it out.

3. Fill in "Project facts" in `AGENTS.md`. The commands stop until the agreement line says "yes".
4. Save the customer's request as `request.md`. To practice, use this made-up one:

   ```text
   We lend tools to 400 members. Members forget to return them, so others cannot borrow them.
   Volunteers spend most of Saturday morning phoning people. We cannot replace our loan system
   this year, and some members have no email address.
   ```

5. Start Claude Code:

   ```bash
   docker compose run --rm claude
   ```

   Sign in with the link it shows. Read the trust question, and choose "Yes" if you agree. Then type:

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

- **If you clone a project with Git**, create its `.env` in the project folder:

  ```bash
  echo "STORAGE_NAME=tpm-$(date +%s)" > .env
  echo "HOST_UID=$(id -u)" >> .env
  ```

- **If your project already has `.env` in Git**, add `.env` to `.gitignore`, run `git rm --cached .env` and commit.
- **On Linux, "Permission denied" in the project folder** means that `.env` has no `HOST_UID` line with your user
  ID. Add it with the second `echo` line above. Then run `docker compose down -v`, which also deletes the session history, and
  `docker compose build`. Sign in again.
- **An existing `CLAUDE.md` or `CLAUDE.local.md`** in the project folder stops Claude Code from loading `AGENTS.md`.
  Add the line `@AGENTS.md` to your `CLAUDE.md`.
- **The container and the settings are safety nets, not walls.** Claude Code can still reach the internet and
  every file in the project folder. The settings stop its file tools from opening common credential files,
  and ask you before it sends, shares or creates things in the tools they list. A script can still read a
  file, so keep secrets out of the folder.

## Add-ons

The container comes with three add-ons, so there is nothing to install. See [Tools](tools.md) for what each one
does and sends.

- **spec-kit**: the first start adds its commands and a `.specify/` folder to your project. Commit them.
- **caveman and ponytail**: their commands are ready, but both modes stay off until you ask for them.

To turn one off, put `docker compose run --rm claude` before the command:

| Add-on | Turn it off |
| --- | --- |
| spec-kit | `specify integration uninstall claude` |
| caveman | `claude plugin disable caveman@caveman --scope local` |
| ponytail | `claude plugin disable ponytail@ponytail --scope local` |

Keep the `.specify/` folder after you remove spec-kit. Without it, the next start adds the commands again.

## Connections

Optional. Read [what each one can see and send](tools.md#connections) first.

- **Fathom, Google Drive, Gmail and Google Calendar**: connect or disconnect them at
  `claude.ai/customize/connectors`, then restart Claude Code. `/mcp` turns one off for this project only.
- **GitHub Issues**: create a
  [fine-grained token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
  for this repository only, with "Issues: read and write". Run this, paste the token and press Enter:

  ```bash
  docker compose run --rm claude bash -c 'read -rsp "Token: " T && claude mcp add --transport http github https://api.githubcopilot.com/mcp/ --header "Authorization: Bearer $T"'
  ```

  To remove it, run `docker compose run --rm claude claude mcp remove github`. Delete the token on GitHub.

## Update or remove

- **Get security fixes**: the system packages are fixed too. Change the image digest and the snapshot dates at the
  top of `.docker/Dockerfile`, then rebuild.
- **Update a tool or add-on**: change its version in `.docker/Dockerfile`, then run `docker compose build`.
  For spec-kit, also run
  `docker compose run --rm claude specify integration upgrade`, which updates the commands in your project.
- **Sign out**: run `docker compose down -v`. This also deletes the session history, which can contain customer
  material. Your project files stay.
- **Remove the container's tools**: run `docker compose down -v --rmi local`.
