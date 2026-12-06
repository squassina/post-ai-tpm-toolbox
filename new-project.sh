#!/bin/sh
# Creates a customer project from the starter kit and builds its container.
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

cp -r -- "$(dirname -- "$0")/starter" "$1"
# An exported CDPATH could lead to another project with the same folder name.
CDPATH= cd -- "$1"

# The process ID keeps two projects made in the same second from sharing a sign-in.
echo "STORAGE_NAME=tpm-$(date +%s)-$$" > .env
echo "HOST_UID=$(id -u)" >> .env

git init -q
git add -A
git commit -qm "Add starter kit"
docker compose build || { echo "The build failed. Fix the cause, then run \"docker compose build\" in $(pwd)." >&2; exit 1; }

echo
echo "Project ready in $(pwd)"
echo "Next: fill in \"Project facts\" in AGENTS.md, save the customer's request as request.md, then run there:"
echo "  docker compose run --rm claude"
