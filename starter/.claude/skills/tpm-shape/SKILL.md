---
name: tpm-shape
description: Draft a pitch from a customer need, then challenge it like a skeptical customer. For the TPM to review.
argument-hint: "[need, as text or a file]"
disable-model-invocation: true
---

# Draft a pitch

Need: $ARGUMENTS

1. Read `AGENTS.md` alone, and wait for the result. Open no other file in the same step, because opening
   a file already shares it with the AI provider. If the file is missing, stop here and tell the user to run
   `/tpm-setup`. If the agreement line does not say "yes", stop here and ask. Otherwise follow the data rules and "How drafts work" in every step below.
2. Read the need. If there is none, stop and ask for it. Read `tpm/game-plan.md`. If it is missing or not
   `Accepted`, stop and say so. Also read the accepted files in `tpm/notes/`, `tpm/spikes/` and
   `tpm/refresh/` that concern this need.
3. If the need does not serve the goal, or goes against the limits or the chosen option of the game plan,
   stop and say so. Do not write a pitch for a different need. The TPM decides whether to change the need
   or the game plan.
4. Write one file, `tpm/pitches/<topic>.md`, from `tpm/templates/pitch.md`:
   - Outline a solution that fits one two-week Build Sprint. If the need is larger, cut it and list what
     you cut under "Left out".
   - Do not add a detailed design, tasks or an effort estimate. The Dev Lead judges whether it fits.
   - Under "Questions from a skeptical customer", ask which part does not solve the problem, what could
     take longer than two weeks and what could be removed.
5. In your reply, name who must accept the draft: the TPM. Say what to check first.
