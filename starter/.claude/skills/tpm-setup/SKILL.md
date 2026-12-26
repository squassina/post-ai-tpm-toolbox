---
name: tpm-setup
description: Set up the current folder for the TPM commands. Adds the project instructions, templates and approval settings, and replaces no existing file.
disable-model-invocation: true
---

# Set up this folder

The other `/tpm-` commands need files from the starter kit. One folder holds one customer project.

1. Tell the user which folder you are in, and which of `AGENTS.md`, `.claude/settings.json`, `.gitignore` and
   `tpm/templates/` it already has. Open no other file. If the folder holds work for another customer, the user must
   choose a new one, so ask if they want to continue here. Wait for the answer.
2. Copy the kit. `-n` keeps every file that already exists:

   ```bash
   kit=$(mktemp -d) && git clone -q --depth 1 https://github.com/squassina/post-ai-tpm-toolbox "$kit" && cp -Rn "$kit/starter/." . ; diff -rq "$kit/starter" . | grep -v '^Only in \.'
   ```

3. The command lists each file that differs from the kit, or is missing. For each one, say what the project's file
   lacks. For `.claude/settings.json`, name every missing `deny` and `ask` rule, because without them the assistant can
   open credential files or send things without asking. Change a file only if the user says so.
4. In your reply, tell the user to fill in "Project facts" in `AGENTS.md`, and to restart the assistant so that it loads
   the settings. Do not fill in the facts yourself. The other commands stop until the agreement line says "yes".
