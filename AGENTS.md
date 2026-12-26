# Instructions for this repository

These are for people and AI assistants who change this repository. The rules are in the
[constitution](.specify/memory/constitution.md). Read it before you change anything.

**The kit is plain files, and its container is optional** (principle VI). The kit must work without Docker.

**This repository's own checks run in the container.** Do not install tools on the host for them. From the
repository root:

```bash
STORAGE_NAME=kit-check docker compose -f starter/compose.yaml run --rm -v "$PWD:/repo:ro" -w /repo claude bash
```

`starter/AGENTS.md` is part of the kit for customer projects. It does not apply to this repository.
