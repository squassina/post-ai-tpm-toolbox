# Quickstart: Validate the Guide

Run after the guide is written, in the container shown in the root [AGENTS.md](../../AGENTS.md). The reading
checks also need a GitHub preview.

## Automatic checks

Run `python3 check.py`, as the root [AGENTS.md](../../AGENTS.md) shows. Expect `ok`. It covers the word count and all
links.

## Reading checks

1. Compare phase names, lengths and roles in the README text, table and diagram with
   [data-model.md](data-model.md). Expect no differences.
2. View the README on GitHub in light and dark themes. Expect every label and arrow to be readable.
3. Go through the 10 audit findings in `history.md`. Expect each to be fixed or marked as no longer
   relevant with a reason.
4. Run each command shown in `docs/` once in a scratch project. Expect the described output.

## Reader checks

1. Give the README to a TPM who has not seen it. Expect them to name the six phases, the cycle length
   and who accepts each output.
2. Ask them to take the sample bet to a reviewed task list. Expect less than 2 hours.
