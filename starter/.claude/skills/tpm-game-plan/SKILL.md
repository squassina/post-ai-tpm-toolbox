---
name: tpm-game-plan
description: Draft a game plan from a customer request, with three design options, risks and open questions. For the TPM and Dev Lead to review.
argument-hint: "[customer request, as text or a file]"
disable-model-invocation: true
---

# Draft the game plan

Customer request: $ARGUMENTS

1. Read `AGENTS.md` alone, and wait for the result. Open no other file in the same step, because opening
   a file already shares it with the AI provider. If the file is missing, stop here and tell the user to run
   `/tpm-setup`. If the agreement line does not say "yes", stop here and ask. Otherwise follow the data rules and "How drafts work" in every step below.
2. Read the request. If there is none, stop and ask for it. Also read the notes in `tpm/notes/` whose
   status is `Accepted`.
3. Write `tpm/game-plan.md` from `tpm/templates/game-plan.md`:
   - Give three options that are really different, including the simplest one that could work. State
     the main trade-off of each.
   - Do not recommend, rank or choose an option.
   - State only limits that a source mentions. Put everything else under open questions or assumptions.
   - For each open question, say who can answer it and whether it needs a Spike.
4. In your reply, name who must accept the draft: the TPM and the Dev Lead, then the customer. List the
   assumptions that would change the options if they are wrong.
