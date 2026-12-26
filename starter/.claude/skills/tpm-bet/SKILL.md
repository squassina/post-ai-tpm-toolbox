---
name: tpm-bet
description: Compare accepted pitches by customer value, risk and learning, without choosing one. For the customer and the team to decide.
argument-hint: "[pitch files, or nothing for accepted pitches that no accepted bet has compared]"
disable-model-invocation: true
---

# Compare the pitches

Pitches: $ARGUMENTS

1. Read `AGENTS.md` alone, and wait for the result. Open no other file in the same step, because opening
   a file already shares it with the AI provider. If the file is missing, stop here and tell the user to run
   `/tpm-setup`. If the agreement line does not say "yes", stop here and ask. Otherwise follow the data rules and "How drafts work" in every step below.
2. Read the named pitches. If none is named, read every pitch in `tpm/pitches/`, except those that an
   accepted file in `tpm/bets/` lists under "Sources". Use only pitches whose status is `Accepted`. Say
   which ones you left out and why. If none is left, stop and say so. Read `tpm/game-plan.md` for the goal.
3. Write `tpm/bets/<YYYY-MM-DD>.md`, with today's date, from `tpm/templates/bet.md`:
   - Use one row for each pitch, in alphabetical order. Take the content from the pitches.
   - With one pitch, add a second row for not building it.
   - Do not recommend, rank, score or choose. Do not compare by effort.
   - Leave the whole "Decision" part empty.
4. In your reply, name who must accept the bet: the customer. Say which questions to settle in the
   meeting. After the customer decides, a person writes the decision.
