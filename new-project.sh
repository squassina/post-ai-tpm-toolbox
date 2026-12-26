#!/bin/sh
# Creates a customer project from the starter kit.
set -eu

if [ $# -ne 1 ] || [ -z "$1" ]; then
  echo "Usage: $0 <new-folder>" >&2
  exit 1
fi
if [ -e "$1" ]; then
  echo "$1 already exists. Choose a new folder for each customer." >&2
  exit 1
fi

# The first commit needs a name and an email. Without them it would fail after the folder exists.
if ! git var GIT_AUTHOR_IDENT >/dev/null 2>&1; then
  echo "Git needs your name and email first. Run these, then run this script again:" >&2
  echo "  git config --global user.name \"Your Name\"" >&2
  echo "  git config --global user.email \"you@example.com\"" >&2
  exit 1
fi

# Work saved inside the kit by mistake would go into the next customer's project.
toolbox=$(dirname -- "$0")
if [ -e "$toolbox/.git" ]; then
  changes=$(git -C "$toolbox" status --porcelain --ignored -- starter)
  if [ -n "$changes" ]; then
    echo "The kit in $toolbox/starter has files or changes that are not part of it:" >&2
    echo "$changes" >&2
    echo "Move customer material out and undo its changes. Commit only what belongs in every project." >&2
    exit 1
  fi
fi

cp -r -- "$toolbox/starter" "$1"
# An exported CDPATH could lead to another project with the same folder name.
CDPATH= cd -- "$1"

git init -q
git add -A
git commit -qm "Add starter kit"

echo
echo "Project ready in $(pwd)"
echo "Next: fill in \"Project facts\" in AGENTS.md, save the customer's request as request.md, then run \"claude\" there."
