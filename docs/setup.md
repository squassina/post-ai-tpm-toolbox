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
2. Copy the kit into a new folder for each customer. The `.env` file gives each project its own sign-in and
   session history, so never copy it to another project:

   ```bash
   git clone https://github.com/squassina/post-ai-tpm-toolbox
   cp -r post-ai-tpm-toolbox/starter my-project
   cd my-project
   echo "STORAGE_NAME=tpm-$(date +%s)" > .env
   git init && git add -A && git commit -m "Add starter kit"
   ```

3. Fill in "Project facts" in `AGENTS.md`. The commands stop until the agreement line says "yes".
4. Save the customer's request as `request.md`. To practice, use this made-up one:

   ```text
   We lend tools to 400 members. Members forget to return them, so others cannot borrow them.
   Volunteers spend most of Saturday morning phoning people. We cannot replace our loan system
   this year, and some members have no email address.
   ```

5. Start Claude Code. The first time, this builds the container, which takes a few minutes and about 2 GB:

   ```bash
   docker compose run --rm claude
   ```

   Sign in with the link it shows. Read the trust question, and choose "Yes" if you agree. Then type:

   ```text
   /tpm-game-plan request.md
   ```

6. Review `tpm/game-plan.md`. Correct it, choose an option with the people named in it, then change the
   status to `Accepted` and add their names and the date. AI does not do this step.

## The commands

| Phase | Command | It drafts |
| --- | --- | --- |
| Game Plan | `/tpm-game-plan request.md` | Three design options, risks and open questions |
| Shape | `/tpm-shape` and the need | One pitch |
| Bet | `/tpm-bet` | A comparison of the accepted pitches |
| Refresh | `/tpm-refresh feedback.md` | Themes with quotes, and changes to try |

For a Spike, fill in `tpm/templates/spike.md`. After the Bet, see [From bet to sprint](sprint-with-ai.md).

## Good to know

- **On Linux, "Permission denied" in the project folder** means that your user ID is not 1000. Rebuild with
  your own ID, and then sign in again:

  ```bash
  docker compose down -v
  HOST_UID=$(id -u) docker compose build
  ```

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

## Update or remove

- **Get security fixes**: the system packages are fixed too. Change the image digest and the snapshot dates at the
  top of `.docker/Dockerfile`, then rebuild.
- **Update a tool or add-on**: change its version in `.docker/Dockerfile`, then run `docker compose build`.
  Add `HOST_UID=$(id -u)` in front if you needed it before. For spec-kit, also run
  `docker compose run --rm claude specify integration upgrade`, which updates the commands in your project.
- **Sign out**: run `docker compose down -v`. This also deletes the session history, which can contain customer
  material. Your project files stay.
- **Remove the container's tools**: run `docker compose down -v --rmi local`.
