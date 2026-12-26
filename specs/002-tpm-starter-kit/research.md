# Research: TPM Starter Kit

Checked on 2026-12-03 with Claude Code 2.1.335 and spec-kit 1.4.7.

## 1. How the kit is delivered

- **Decision**: A `starter/` folder that the reader copies into an empty project folder.
- **Rationale**: One copy gives a working project. One folder per customer also keeps material apart.
- **Alternatives considered**: A GitHub template repository would also copy `specs/` and the history. A
  plugin is easier to update but harder to read and change, and the user chose the kit over it.

## 2. Project instructions

- **Decision**: One `AGENTS.md`, with no `CLAUDE.md`. Each skill also reads `AGENTS.md` itself.
- **Rationale**: Claude Code 2.1.277 and later reads `AGENTS.md` when there is no `CLAUDE.md` in the
  folder or above it. Other assistants can use the same file. Setup must warn that an existing
  `CLAUDE.md` or `CLAUDE.local.md` replaces it. The skills read the file because the data rules must hold
  then too.
- **Checked**: `/context all` lists `AGENTS.md` as loaded in a normal folder. Claude Code loaded no project
  instructions at all in a session's own scratch folder, so do not test there.
- **Alternatives considered**: Two files with the same content would drift apart.
- **Source**: [memory documentation](https://code.claude.com/docs/en/memory#agents-md)

## 3. New skills

- **Decision**: `tpm-notes`, `tpm-game-plan`, `tpm-shape`, `tpm-bet` and `tpm-refresh`, started only by the
  user (`disable-model-invocation: true`).
- **Rationale**: These are the gaps left by spec-kit, which starts after a bet is approved. The TPM
  decides when a phase document is drafted. Claude Code skills follow the open
  [Agent Skills](https://agentskills.io) standard, but the field that stops automatic use belongs to
  Claude Code.
- **Alternatives considered**: One large skill is harder to review. Spike and Build Sprint skills would
  repeat the spike prompt, spec-kit and ponytail.
- **Source**: [skills documentation](https://code.claude.com/docs/en/skills)

## 4. Templates

- **Decision**: Keep them in `tpm/templates/`, outside the skills.
- **Rationale**: People without AI, or with another assistant, can find and use them.
- **Alternatives considered**: A template inside each skill is hidden in a dot folder, and the spike
  template has no skill.

## 5. Third-party skills

- **Decision**: Build spec-kit, caveman and ponytail into the image. The owner asked for this on 2026-12-03. It
  replaces the first decision, which was that readers install each one.
  - caveman and ponytail go into a plugin seed folder, from their release tags. `enabledPlugins` in
    `settings.json` turns them on, and two environment variables keep their modes off.
  - `specify init` runs during the build. The project folder does not exist then, so the entrypoint copies the
    result into a project that has no `.specify/`, and never replaces a file.
- **Rationale**: Setup has fewer steps, and everyone gets the same versions. With the modes off, customer
  documents keep normal prose.
- **Checked** in the container, without signing in:
  - The first session lists 10 spec-kit commands, the caveman and ponytail commands and the caveman agents.
    This needs the list of add-on sources in new storage. Without it, they appear only in the second session.
  - No kit file changes, and a second start keeps edits.
  - The start hooks add no instructions with the modes off, and do with them on.
  - A new version in the Dockerfile is used with existing storage.
  - Disabling caveman removes its commands. Removed spec-kit commands stay removed while `.specify/` exists.
- **Limits**: Storage made by an older image lists the add-ons only from its second session.
- **Alternatives considered**: Copies in the kit would go out of date.
- **Source**: [plugins in containers](https://code.claude.com/docs/en/plugins/org#seed-containers-and-ci)

## 6. Safe defaults

- **Decision**: `deny` rules for reading `.env` files, key files and a `secrets/` folder. `ask` rules for
  sending mail, changing events, sharing files and creating issues.
- **Rationale**: Deny rules block in every mode, and tools matched by an ask rule still prompt in auto
  mode. Both apply before the folder is trusted.
- **Limits**: These rules cover the assistant's file tools and the named connector tools. They are not a
  security boundary: a script can still read a file. Tool names can change, so they are checked on each
  update. The data rules still tell readers to keep secrets out of the folder.
- **Source**: [permissions documentation](https://code.claude.com/docs/en/permissions)

## 7. Models

- **Decision**: Recommend by kind of work and use the aliases `haiku`, `sonnet`, `opus` and `fable`. Do not
  set a model in the kit or in a skill.

  | Work | Start with | Change when |
  | --- | --- | --- |
  | Clean up notes, short summaries | `haiku` | It misses points that are in the source |
  | Pitches, status updates, feedback themes | `sonnet` | It has the facts and still reasons badly |
  | Game plan, bet comparison, sprint package | `opus` | The work is routine, so `sonnet` is enough |
  | A long, unclear problem that `opus` could not solve | `fable` | The problem is clear again |

- **Rationale**: Anthropic advises smaller models for routine work and larger ones for complex or unclear
  work, with the default effort. Check the context first when a result is wrong. The mapping to TPM
  work is our opinion and will be marked as such. Aliases follow new versions. Plans differ, and Fable
  can be billed separately, so a fixed model could fail or cost more.
- **Alternatives considered**: Exact model names go out of date. A comparison of providers was not
  chosen by the user and would need constant testing.
- **Sources**: [model configuration](https://code.claude.com/docs/en/model-config),
  [choosing a model and effort level](https://claude.com/blog/claude-model-and-effort-level-in-claude-code)

## 8. Other assistants

- **Decision**: One short section. Templates and `AGENTS.md` are plain Markdown and carry over. Skills may
  carry over where the assistant supports Agent Skills. `settings.json` does not, so its protections are
  lost. spec-kit supports other assistants through `--integration`.
- **Rationale**: This is useful without promising what was not tested. The section will say "not tested".

## 9. Work tracking

- **Decision**: GitHub Issues through spec-kit's optional extension: `specify extension add github`, then
  `/speckit-github-taskstoissues`.
- **Rationale**: spec-kit removed this command from its core. The extension stops if the remote is not
  GitHub, and skips task IDs that already have an issue, open or closed.
- **Checked**: The extension installs in a scratch project. Creating issues was not tested.
- **Risk**: It matches issues by task ID alone, and each sprint package starts again at `T001`. In a
  repository used for several sprints, a new `T001` can be skipped because an old one exists. Test this
  in step 8 of the plan. If it is confirmed, document one way around it, such as continuing the task numbers.
- **Needs**: The GitHub MCP server and an access token. Setup uses a token limited to one repository and
  stored in the container's own storage, outside the project folder.
- **Alternatives considered**: Our own export skill would repeat a maintained tool.
- **Source**: [extension documentation](https://github.com/github/spec-kit/tree/v1.4.7/extensions/github)

## 10. Meeting notes, documents, email and calendar

- **Decision**: Use claude.ai connectors (Fathom, Google Drive, Gmail, Google Calendar), connected by each
  person. The kit has no `.mcp.json`. Every skill also accepts a local file.
- **Rationale**: Connectors belong to a person's account and reach Claude Code automatically after a
  claude.ai login. Gmail and Google Calendar do not support sign-in from a project file.
- **Limits**: Connectors do not load with an API key or a third-party provider. They can reach the whole
  account, not only one customer, so requests must name the customer, meeting or file.
- **Alternatives considered**: A shared `.mcp.json` would prompt everyone to connect tools they may not
  use.
- **Source**: [connector documentation](https://code.claude.com/docs/en/mcp#use-mcp-servers-from-claude-ai)

## 11. Docker instead of local installs

- **Decision**: `starter/compose.yaml` and `starter/.docker/Dockerfile`. The image holds Claude Code and the
  add-ons from section 5 at fixed versions. Readers run `docker compose run --rm claude`, and put a command after it to run
  something else.
- **Rationale**: Two files work with any editor and on any system with Docker. The build uses only the
  `.docker/` folder, so customer files never enter the image. The container gets the project folder and one
  volume. `STORAGE_NAME` in `.env` names the volume, so each project has its own sign-in and session history.
- **Checked** in a prototype with Docker 29.10.1 and Compose 5.8.1:
  - It runs as a non-root user and has no Docker socket or host credentials.
  - Files it creates belong to the host user, whose ID is 1000.
  - `AGENTS.md` loads.
  - This repository's word, JSON, Git and link checks run in it, with the repository mounted read-only.
- **Not checked**: sign-in, which needs a person, and Docker on macOS or Windows.
- **Limits**:
  - The image takes about 1.9 GB.
  - On Linux, a user whose ID is not 1000 cannot write files with the default build. Tested with ID 1234:
    deleting the volume and rebuilding with `HOST_UID` fixes it.
  - The container can reach the whole internet, and every file in the project folder. Permission rules
    and data rules still apply.
  - Claude Code does not update itself there. A new version is a change to the Dockerfile.
  - Copying `.env` to another project shares its storage. Setup says not to.
  - The base image has a digest and system packages come from a dated Debian snapshot, so security fixes arrive
    only when someone changes both.
- **Alternatives considered**:
  - A Dockerfile inside `compose.yaml` would be one file, but it failed without the `buildx` plugin.
  - A dev container is documented by Anthropic, but needs an editor that supports it. It also installs the
    latest Claude Code, not a fixed version.
  - A firewall in the container needs extra permissions and a list of allowed sites to maintain.
- **Where the rule lives**: principle VI of the constitution. A short root `AGENTS.md` points to it, because
  assistants read the constitution only during Spec Kit commands.
- **Source**: [Claude Code in containers](https://code.claude.com/docs/en/devcontainer)

## 12. Corrections from the audit

An audit on 2026-12-04 found these problems by reading the files. The fixes passed
their checks on Linux the same day, with the two changed commands run in a signed-in container.

### Finding what is new

- **Decision**: `/tpm-refresh` and `/tpm-bet` skip files that an accepted refresh or bet lists under "Sources".
  A file the user names is always used.
- **Rationale**: Notes carry the meeting date, so notes accepted after a later refresh were skipped for good.
  Pitches stay `Accepted`, so finished and losing pitches came back in every bet.
- **Alternatives considered**: A new status such as `Done` needs one more manual step, and someone will forget it.

### Local values in `.env`

- **Decision**: Add `starter/.gitignore` with `.env`. Setup writes `STORAGE_NAME` and `HOST_UID` to `.env`.
- **Rationale**: Setup committed `.env`, so a clone on the same machine shared sign-in and session history.
  With `HOST_UID` in the file, rebuilds keep the right user ID and the repair steps can go.
- **Limits**: Each clone needs its own `.env`, and Compose says so when it is missing. A project that already
  committed the file also needs `git rm --cached .env`. A host user with ID 0 must leave out `HOST_UID`. Passing
  the host ID on macOS and Windows is not tested.
- **Alternatives considered**: A name made from the folder would be shared by two folders with the same name.

### Setup script

- **Decision**: `new-project.sh` at the repository root does step 2 of the setup. The owner asked for it.
- **Rationale**: It stops if the folder exists, and gives each project its own storage name. It stays outside
  `starter/`, because a customer project does not need it. It builds the image, so an old one with the same folder
  name is not used.
- **Alternatives considered**: Starting Claude Code from the script would skip the project facts and the request.

### Names

- **Decision**: "Accepted by" holds a role and a date. The owner chose this on 2026-12-04. `starter/AGENTS.md`
  also lists names as personal data, as `docs/tools.md` does.
- **Rationale**: Later commands read accepted documents, so a name there reaches the AI provider.
- **Limits**: The document no longer shows which person accepted it.
- **Alternatives considered**: Keeping names needs an exception to the data rules and a clear customer agreement.

### Where the connections go

- **Decision**: Put the connection entries in `docs/tools.md`, and only connect and remove steps in
  `docs/setup.md`.
- **Rationale**: `docs/setup.md` has 780 of its 1,000 words. Five entries with seven fields would not fit, and
  `docs/tools.md` already uses that format.
- **Alternatives considered**: A higher word limit makes the first setup longer for people with no connections.

## 13. Corrections from the second audit

An audit on 2026-12-06 found two more problems.

### Git identity before the copy

- **Decision**: `new-project.sh` runs `git var GIT_AUTHOR_IDENT` before it copies anything, and stops with the two
  commands that set a name and an email. That command fails exactly when a commit would. Checking only the email
  misses a missing name, and stops people whose email Git can guess.
- **Rationale**: Without them the first commit fails after the folder exists, and the script then refuses a second
  run. Many TPMs have never set them.
- **Alternatives considered**: Committing with a fixed author would hide who made the project. Deleting the folder
  on failure risks deleting the wrong folder.

### Approval before publishing with Git

- **Decision**: `git push`, `gh pr create`, `gh pr comment`, `gh pr review`, `gh issue comment` and `gh api` are in
  `permissions.ask`, with the GitHub MCP tools that create a pull request or a comment. The owner chose this on
  2026-12-06 (FR-008).
- **Rationale**: `starter/AGENTS.md` says nothing is published without a person's approval. An `ask` rule still
  applies after someone allows `git` or `gh` for the session.
- **Limits**: A rule matches the start of a command, so a form such as `git -C <folder> push` is not covered. The
  settings are a safety net, as `docs/setup.md` says. `gh api` also reads, but the default mode asks before a
  command anyway, so asking costs little.
- **Alternatives considered**: Only `git push` would leave comments, which also publish, without a check.

## 14. Approval for saving and trashing

- **Decision**: The Google Drive tools `create_file`, `copy_file`, `update_file` and `trash_file`, and the Gmail tools
  `trash_message` and `trash_thread`, are in `permissions.ask`. The owner chose this on 2026-12-25 (FR-008).
- **Rationale**: A file saved in a shared folder reaches other people without a sharing step, and trashing can lose
  customer material.
- **Limits**: The names come from the connectors' tool list on 2026-12-25. T033 confirms that each one asks.
  Drafting, labeling and marking email as spam, and deleting a draft, have no rule.

## 15. Container optional

- **Decision**: The kit is used with the reader's own Claude Code, and the container is an option. The owner chose this
  on 2026-12-25. It replaces "every tool in Docker" in sections 5 and 11, whose container details still hold.
- **Rationale**: The skills are text that reads `AGENTS.md` and `tpm/templates/`. Requiring Docker added a 2 GB build
  and a second sign-in before the first draft.
- **Add-ons**: `enabledPlugins` moved from the project settings to the user settings in the image. In the project, it
  would name add-ons that most readers do not have.
- **Limits**: Without the container, Claude can reach every file the reader can, and projects share a sign-in, personal
  settings and one place for session history. `docs/setup.md` says so. `claude purge` deletes one project's history.
- **Alternatives considered**: Removing the container would lose separation between customers and the environment for
  this repository's checks.

## 16. Corrections from the connection test

The results are in [quickstart.md](quickstart.md), under "Results of T033".

- **Decision**: `permissions.ask` names Google tools for any server (`mcp__*__send_message`), GitHub tools by pattern
  (`mcp__github__create_*`), and `git push` with options before it (`Bash(git * push*)`).
- **Rationale**: The same Gmail tool is `mcp__claude_ai_Gmail__send_message` from claude.ai, and
  `mcp__plugin_small-business_gmail__send_message` from a plugin. The old rules matched only the first. The GitHub
  server has 19 tools that write, and the old rules covered one. This replaces the limit on `git -C` in section 13.
- **Limits**: A tool with a new kind of name is not covered. `Bash(git * push*)` can also ask about a harmless command
  that contains the word "push". The plugin names were not tested, because the test session did not load them.
- **Task numbers**: The risk in section 9 is confirmed. The way around it is to continue the numbers from the last issue.
- **Source**: [permission patterns](https://code.claude.com/docs/en/permissions)

## 17. Automatic checks

- **Decision**: `check.py` replaces the commands in both quickstarts, and `.github/workflows/check.yml` runs it on every
  pull request. The owner approved this on 2026-12-25.
- **Rationale**: Nothing ran the checks unless someone remembered. Who accepts a document, the approval rules, versions and
  step 1 of each skill are written in several places, and `docs/tools.md` already had an old caveman version.
- **Limits**: It compares text, so a person still reads the full change. It tests approval rules with its own copy of
  the pattern matching in Claude Code. A site that refuses robots or does not answer is not an error.
- **Alternatives considered**: A link checker and a Markdown linter would be two more tools to pin, and neither covers
  the copied facts.

## 18. Container removed

- **Decision**: The kit has no container. The owner chose this on 2026-12-25. It replaces sections 11 and 15, and the
  container parts of section 5.
- **Rationale**: The kit is a set of skills, and none of them uses a container. It was two files, a section of the setup
  page and four versions to keep current.
- **What is lost**: In a test on the owner's machine, commands outside the container could read `~/.ssh`, the GitHub
  sign-in and the other project folders. Inside it, they could not. Without it, "use only this customer's material" is
  an instruction, not a barrier. `docs/setup.md` says so, and suggests another user account for real separation.
- **Checks**: `check.py` needs only Python 3, so it runs without a container. Versions are compared with the "Checked
  with" lines in `docs/tools.md`, because there is no Dockerfile to compare them with.
- **Alternatives considered**: Claude Code's own sandbox lets commands read most files by default, and does not cover its
  file tools, so it is not a replacement.

## 19. Gaps found by a fresh audit

- **Decision**: Every `gh` command asks first (`Bash(gh *)`), with four more Drive tools and Gmail's `create_filter`.
  `check.py` also requires the main safety rules and the phase facts in `README.md`. `new-project.sh` stops when
  `starter/` has uncommitted files or changes. The owner chose this on 2026-12-25.
- **Rationale**: `docs/tools.md` promised approval for every GitHub action that writes, but `gh pr merge` and others had
  no rule. A list of the commands that write would miss new ones. Deleting a safety rule still gave `ok`.
- **Limits**: A `gh` command that only reads also asks. The new rules were tested against the patterns, not in a live
  session. `check.py` finds a deleted rule, not one that another sentence contradicts.

## 20. One-line install

- **Decision**: `npx skills add squassina/post-ai-tpm-toolbox --skill 'tpm-*'`, then `/tpm-setup`. The owner asked for the
  one-line install on 2026-12-25.
- **Rationale**: The installer copies only skill folders, but the commands need `AGENTS.md`, the templates and the approval
  settings. `/tpm-setup` gets them from this repository, so there is no second copy to keep current.
- **Tested** with version 1.12.2 of the installer: without `--skill` it offers only the `speckit-*` skills. A `skills/`
  folder at the root hides the commands in `starter/`, so `tpm-setup` is beside them.
- **Limits**: It needs Node.js, and the installer sends usage data unless `DISABLE_TELEMETRY=1` is set. The approval settings
  load after a restart.
- **Alternatives considered**: Copies of the templates in every skill would break "One Source per Fact".

## Open items

No clarification is open. The task ID risk in section 9 is confirmed, and section 16 has the way around it.
