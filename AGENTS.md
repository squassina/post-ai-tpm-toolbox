# Instructions for this repository

These are for people and AI assistants who change this repository. The rules are in the
[constitution](.specify/memory/constitution.md). Read it before you change anything.

**The kit is plain files, and its container is optional** (principle VI). The kit must work without Docker.

**Run the checks before you finish a change.** They run in the kit's container, so install nothing on the host. GitHub
runs them on every pull request. From the repository root:

```bash
STORAGE_NAME=kit-check docker compose -f starter/compose.yaml run --rm -v "$PWD:/repo:ro" -w /repo claude python3 check.py
```

When a check fails, its message says what to correct. For a shell in the container, replace `python3 check.py` with
`bash`.

`starter/AGENTS.md` is part of the kit for customer projects. It does not apply to this repository.
