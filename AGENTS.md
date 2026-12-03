# Instructions for this repository

These are for people and AI assistants who change this repository. The rules are in the
[constitution](.specify/memory/constitution.md). Read it before you change anything.

**Use Docker, not local installs** (principle VI). Do not install tools on the host, and do not write steps
that ask a reader to. Only Docker, Git, an editor and a browser belong on the host.

Run checks in the starter kit's container, from the repository root:

```bash
STORAGE_NAME=kit-check docker compose -f starter/compose.yaml run --rm -v "$PWD:/repo:ro" -w /repo claude bash
```

`starter/AGENTS.md` is part of the kit for customer projects. It does not apply to this repository.
