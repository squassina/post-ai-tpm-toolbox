# Instructions for this repository

These are for people and AI assistants who change this repository. The rules are in the
[constitution](.specify/memory/constitution.md). Read it before you change anything.

**The kit is only plain files** (principle VI). Do not add a container or an add-on to it.

**Run the checks before you finish a change.** They need Python 3 and nothing else. The GitHub workflow that runs them
is turned off for now, so nothing runs them for you. From the repository root:

```bash
python3 check.py
```

When a check fails, its message says what to correct.

`starter/AGENTS.md` is part of the kit for customer projects. It does not apply to this repository.
