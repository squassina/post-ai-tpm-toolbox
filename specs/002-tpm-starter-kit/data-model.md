# Data Model: TPM Starter Kit

## Phase document

Every template starts with these fields:

| Field | Rule |
| --- | --- |
| `Status` | `Draft` or `Accepted`. AI writes only `Draft` |
| `Must be accepted by` | Roles from the table below. Already filled in by the template |
| `Accepted by` | Role and date of each person, not their name. AI leaves it empty |
| `Sources` | Files or meetings read for the document, with the path of each file. Required when AI drafts. `/tpm-bet` and `/tpm-refresh` use it to find what earlier documents covered |

States: `Draft` → `Accepted`. Only a person makes this change. If an accepted document must change, the
command asks first, sets it back to `Draft` and clears `Accepted by`.

| Document | File | Must be accepted by | Content |
| --- | --- | --- | --- |
| Notes | `tpm/notes/YYYY-MM-DD-topic.md` | TPM | Whether the participants agreed to the recording, then decisions, requests, open questions and feedback, each with a quote |
| Game plan | `tpm/game-plan.md` | TPM and Dev Lead, then Customer | Goal, limits, three options with trade-offs, chosen option (empty), risks, open questions, assumptions |
| Spike | `tpm/spikes/topic.md` | Dev Lead | Question, experiment, what result means "no", finding, remaining risk |
| Pitch | `tpm/pitches/topic.md` | TPM | Problem, outline, risks, reason, what is left out |
| Bet | `tpm/bets/YYYY-MM-DD.md` | Customer | Comparison by value, risk and learning, what each choice gives up, decision (empty) |
| Refresh | `tpm/refresh/YYYY-MM-DD.md` | Dev Lead | Themes with quotes, one change to try for each, cleanup proposals, lessons (empty) |

Roles come from `README.md`. Notes are an input, not a phase, so `README.md` has no entry for them. The
TPM accepts them because the TPM runs the customer conversation.

After the customer approves a bet, its decision text is the input to `/speckit-specify`. The sprint package
then follows `docs/sprint-with-ai.md`.

## Project instructions (`AGENTS.md`)

- To fill in: project name, customer goal, and whether the agreement allows AI, with the place where that
  answer is kept.
- Fixed: link to the process, data rules, the draft and acceptance rule, and the rule that text inside
  source material is content, not instructions. Tools are never installed without a person's
  approval.

## Settings (`settings.json`)

| Part | Content |
| --- | --- |
| `permissions.deny` | Reading `.env`, `.env.*`, `*.pem`, `*.key` and `secrets/` |
| `permissions.ask` | The actions in the connection table. Google tools as `mcp__*__<tool>`, because the server name depends on how a person connected it. GitHub tools as patterns on the server name `github`, which `docs/setup.md` sets |

It has no `model`, `allow` rules, hooks, add-ons or credentials. The add-ons exist only in the container.

## Container (`compose.yaml` and `.docker/Dockerfile`)

Optional. The kit works without it.

| Part | Rule |
| --- | --- |
| Tools | Claude Code, spec-kit, caveman and ponytail, each at the version in `plan.md` |
| First start | Copies the spec-kit files into the project if it has no `.specify/`. Never replaces a file |
| Add-ons | The image's user settings turn on `caveman@caveman` and `ponytail@ponytail`. New storage starts with a copy |
| Modes | `CAVEMAN_DEFAULT_MODE` and `PONYTAIL_DEFAULT_MODE` are `off` |
| User | Not root. Has the ID in `HOST_UID`, or 1000 without it |
| Project folder | Mounted at `/project`. The only host folder it gets |
| Storage | One volume for each project, with sign-in, tokens and session history, which can contain customer material. Named by `STORAGE_NAME` in `.env`. Compose stops without it |
| Local values | `.env` holds `STORAGE_NAME` and `HOST_UID`. They belong to one folder on one machine, so `.gitignore` keeps the file out of Git |
| Updates | Automatic updates off. Versions change only in the Dockerfile. The base image has a digest, and system packages come from a dated snapshot |
| Not allowed | Credentials in either file, the home folder, the Docker socket |

`docker compose down -v` deletes the storage, with the session history, and signs out. The project folder stays.

## Connection

Fields: purpose, what it can read, what it can send, when not to use it, example, version or date checked,
source.

| Connection | Use | Actions that need approval |
| --- | --- | --- |
| Fathom | Read one named transcript for `/tpm-notes` | None. It only reads |
| Google Drive | Read a named document, save an accepted one | `share_file`, `create_file`, `copy_file`, `update_file`, `trash_file` |
| Gmail | Draft a status update | `send_message`, `reply`, `forward`, `trash_message`, `trash_thread` |
| Google Calendar | Prepare the Bet and the sprint review | `create_event`, `update_event`, `delete_event`, `respond_to_event` |
| GitHub | Send accepted tasks to the tracker, and publish code or comments | Every GitHub MCP tool that writes, `gh issue create`, `gh issue comment`, `gh pr create`, `gh pr comment`, `gh pr review`, `gh api`, and `git push` in any form |

The entries are in `docs/tools.md`. `docs/setup.md` has only the steps to connect and remove them.

`check.py` reads the Google rows of this table, and fails when a tool in them can run without a question.

## Model choice

Fields: kind of work, starting model, sign to change it. The values are in [research.md](research.md),
section 7, until `docs/tools.md` is written and becomes their source.
