---
name: tpm-refresh
description: Group feedback into themes with exact quotes, and suggest one change to try for each. For the Dev Lead to review.
argument-hint: "[feedback file, or nothing for accepted notes that no accepted refresh has used]"
disable-model-invocation: true
---

# Draft the refresh summary

Feedback: $ARGUMENTS

1. Read `AGENTS.md` alone, and wait for the result. Open no other file in the same step, because opening
   a file already shares it with the AI provider. If the file is missing, stop here and tell the user to run
   `/tpm-setup`. If the agreement line does not say "yes", stop here and ask. Otherwise follow the data rules and "How drafts work" in every step below.
2. Read the named feedback. If none is named, read the accepted notes in `tpm/notes/` that no accepted file
   in `tpm/refresh/` lists under "Sources", whatever their date. If there is no feedback, stop and ask for
   it. Read the last accepted file in `tpm/bets/`, if there is one, to see what was promised.
3. Write `tpm/refresh/<YYYY-MM-DD>.md`, with today's date, from `tpm/templates/refresh.md`:
   - Copy each quote exactly. Search for it in the source before you finish, and remove it if it is not
     there. Give the speaker's role, not their name.
   - Keep criticism as strong as it was said. A comment that fits no theme gets its own.
   - Suggest one small change for each theme. Base cleanup proposals on the feedback or the bet.
   - Leave "Lessons" empty. The team writes them.
4. In your reply, name who must accept the draft: the Dev Lead. Say which themes rest on one comment.
