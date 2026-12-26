# Implementation Plan: AI Developer Agents in the Build Sprint

**Branch**: `013-ai-developer-agents` | **Date**: 2026-12-25 | **Spec**: [spec.md](spec.md)

## Summary

Add one guide page about managing AI developer agents, one starter kit template that records who does each task, and short
links to them. `check.py` protects the rules that matter most.

## Technical Context

**Language/Version**: Markdown, and Python 3 for `check.py`

**Primary Dependencies**: None new

**Testing**: `python3 check.py`, and [quickstart.md](quickstart.md)

**Constraints**: `README.md` has at most 2,000 words and names no product. The page has at most 1,200 words. No new command,
and no change to `starter/.claude/settings.json`

## Constitution Check

| Principle | How the plan meets it | Result |
| --- | --- | --- |
| I. People Decide, AI Drafts | One responsible Dev for each agent task. A person reviews and merges. An agent is a worker, not a role | Pass |
| II. One Source per Fact | `README.md` decides roles. `check.py` compares the limits on the page with the template | Pass |
| III. Every Practice Is Usable | Two prompts, a review list, a template and a worked example. Advice is marked as opinion | Pass |
| IV. Tools Serve the Process | The Claude Code and GitHub steps are in the last section only | Pass |
| V. Short and Plain | One page and one template. Existing pages have no room for this, and only get links | Pass |
| VI. Files Only | One Markdown template. Agents and add-ons stay optional | Pass |

## Project Structure

```text
docs/build-with-agents.md               # New: the guide page
starter/tpm/templates/sprint-board.md   # New: limits, and who does each task
README.md                               # Changed: two sentences in Build Sprint
docs/sprint-with-ai.md, docs/setup.md   # Changed: links
check.py                                # Changed: agents(), one word limit, one template
specs/002-tpm-starter-kit/data-model.md # Changed: one row, because it lists every template
```

## Complexity Tracking

No constitution violations.
