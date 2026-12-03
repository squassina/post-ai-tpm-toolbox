# Quickstart: Validate the Guide

Run after the guide is written, in the container shown in the root [AGENTS.md](../../AGENTS.md). The reading
checks also need a GitHub preview.

## Automatic checks

1. Word count. Expect 2,000 or less:

   ```bash
   wc -w README.md
   ```

2. Web links. Expect no output:

   ```bash
   grep -ohE 'https?://[^) >"]+' README.md docs/*.md history.md | tr -d '`' | sort -u |
   while read -r u; do
     c=$(curl -sL -m 20 -o /dev/null -w '%{http_code}' "$u")
     [ "$c" = 200 ] || echo "$c $u"
   done
   ```

   `history.md` quotes the original dead `SPRINT-STRUCTURE` link. That one 404 is expected.

3. Local links. Expect no output:

   ```bash
   python3 - <<'PY'
   import re, pathlib
   for f in [pathlib.Path("README.md"), pathlib.Path("history.md"), *pathlib.Path("docs").glob("*.md")]:
       for t in re.findall(r"\]\((?!https?:|#)([^)#\s]+)", f.read_text()):
           if not (f.parent / t).exists():
               print(f, t)
   PY
   ```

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
