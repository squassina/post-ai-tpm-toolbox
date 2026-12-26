"""Checks this repository. Run it in the kit's container, as AGENTS.md shows."""
import json
import re
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from fnmatch import fnmatchcase
from pathlib import Path

errors = []
text = {p: p.read_text() for p in [
    Path("README.md"), Path("AGENTS.md"), Path("history.md"), *Path("docs").glob("*.md"),
    *Path("starter").rglob("*.md"), *Path("specs/002-tpm-starter-kit").glob("*.md")]}
README, SETUP, TOOLS = (text[Path(p)] for p in ("README.md", "docs/setup.md", "docs/tools.md"))
MODEL = text[Path("specs/002-tpm-starter-kit/data-model.md")]
SKILLS = {p.parent.name: t for p, t in text.items() if p.name == "SKILL.md"}
TEMPLATES = {p.stem: t for p, t in text.items() if p.parent.name == "templates"}


def expect(ok, message):
    if not ok:
        errors.append(message)


def first(pattern, source, where):
    found = re.search(pattern, source, re.M | re.S)
    expect(found, f"{where}: nothing matches {pattern!r}. Restore the text, or change check.py with it.")
    return found[1] if found else ""


def limits():
    for name, words, limit in (("README.md", README, 2000), ("docs/setup.md", SETUP, 1000)):
        count = len(words.split())
        expect(count <= limit, f"{name}: {count} words, limit {limit}. Cut text, or move detail to docs/tools.md.")
    for name in re.findall(r"claude|spec-?kit|caveman|ponytail|fathom|gmail|fable|sonnet|opus|haiku", README, re.I):
        errors.append(f"README.md names {name!r}. The process names no product (principle IV). Use docs/tools.md.")


def acceptance():
    def roles(words):
        return re.sub(r"\bthe |[.,]", "", re.sub(r"\s+", " ", words).lower()).strip()

    documents = {"notes": None, "game-plan": "Game Plan", "spike": "Spike", "pitch": "Shape", "bet": "Bet", "refresh": "Refresh"}
    skills = {"pitch": "tpm-shape", "spike": None}
    expect(set(TEMPLATES) == set(documents), "starter/tpm/templates: a template was added or removed. Add it to acceptance() in check.py.")
    for name, phase in documents.items():
        row = name.replace("-", " ").capitalize()
        found = {
            "template": first(r"^- \*\*Must be accepted by\*\*: (.*?)$", TEMPLATES.get(name, ""), f"template {name}"),
            "data-model.md": first(rf"^\| {row} \| `tpm/[^|]*\| ([^|]*) \|", MODEL, "data-model.md"),
        }
        if phase:
            section = first(rf"^### {phase}$(.*?)(?=^##)", README, "README.md")
            found["README.md"] = first(r"^- \*\*Accepted by\*\*: (.*?)(?: for the bet|\.$)", section, f"README.md, {phase}")
        skill = skills.get(name, f"tpm-{name}")
        if skill:
            found[skill] = first(r"must accept the (?:draft|bet): (.*?)\.\s", SKILLS.get(skill, ""), skill)
        expect(len({roles(r) for r in found.values()}) == 1,
               f"{name}: the places that say who accepts it disagree: {found}. README.md decides, so change the others.")


def approvals():
    settings = json.loads(Path("starter/.claude/settings.json").read_text())
    expect(set(settings) <= {"$schema", "permissions"} and set(settings["permissions"]) == {"deny", "ask"},
           "settings.json: only 'deny' and 'ask' rules belong here. Add-ons go in the Dockerfile, because most readers do not have them.")
    for rule in ("Read(.env)", "Read(.env.*)", "Read(*.pem)", "Read(*.key)", "Read(secrets/**)"):
        expect(rule in settings["permissions"]["deny"], f"settings.json: the deny rule {rule} is missing, so AI can open credential files.")

    def asks(call):
        for rule in settings["permissions"]["ask"]:
            rule = rule[5:-1] if rule.startswith("Bash(") else rule
            # A trailing " *" also matches the bare command, but only when it is the rule's only wildcard.
            if fnmatchcase(call, rule) or (rule.endswith(" *") and rule.count("*") == 1 and call == rule[:-2]):
                return True
        return False

    must_ask = ["git push", "git push origin main", "git -C . push", "gh issue create -t x", "gh issue comment 1",
                "gh pr create", "gh pr comment 1", "gh pr review 1", "gh api repos/x"]
    for service, plugin in (("Google Drive", "google-drive"), ("Gmail", "gmail"), ("Google Calendar", "google-calendar")):
        tools = re.findall(r"`(\w+)`", first(rf"^\| {service} \|[^|]*\|([^|]*)\|", MODEL, "data-model.md"))
        expect(tools, f"data-model.md: the {service} row lists no tool that needs approval.")
        # The same tool has another server name when a plugin provides it.
        for server in ("claude_ai_" + service.replace(" ", "_"), "plugin_small-business_" + plugin):
            must_ask += [f"mcp__{server}__{tool}" for tool in tools]
    must_ask += ["mcp__github__" + tool for tool in (
        "issue_write sub_issue_write add_issue_comment update_issue_comment update_issue_status create_pull_request "
        "update_pull_request update_pull_request_branch merge_pull_request pull_request_review_write "
        "add_comment_to_pending_review add_reply_to_pull_request_comment request_copilot_review create_branch "
        "create_or_update_file delete_file push_files create_repository fork_repository").split()]
    for call in must_ask:
        expect(asks(call), f"settings.json: {call!r} can run without a person's approval (FR-008). Add an 'ask' rule that matches it.")
    for call in ("git status", "mcp__github__list_issues", "mcp__claude_ai_Gmail__get_message"):
        expect(not asks(call), f"settings.json: {call!r} only reads, but an 'ask' rule matches it. Make that rule narrower.")


def versions():
    dockerfile = Path("starter/.docker/Dockerfile").read_text()
    pins = {
        "Claude Code": first(r"claude-code@([\d.]+)", dockerfile, "Dockerfile"),
        "spec-kit": first(r"specify-cli==([\d.]+)", dockerfile, "Dockerfile"),
        "caveman": first(r"/caveman#v([\d.]+)", dockerfile, "Dockerfile"),
        "ponytail": first(r"/ponytail#v([\d.]+)", dockerfile, "Dockerfile"),
    }
    for path, content in text.items():
        if path.parent.name != "docs" and path.name != "plan.md":
            continue
        # "2.1.277 or later" is the oldest version that reads AGENTS.md, not the version in the container.
        for tool, version in re.findall(r"(Claude Code|spec-kit|caveman|ponytail)(?:/tree/v|\s)(\d+\.\d+\.\d+)(?!\d| or later)", content):
            expect(version == pins[tool], f"{path}: {tool} {version}, but the Dockerfile has {pins[tool]}. Check the tool again, then change the text.")
    for tool, version in pins.items():
        expect(f"**Checked with**: {tool} {version}" in TOOLS, f"docs/tools.md: no 'Checked with' line for {tool} {version}, the version in the Dockerfile.")


def copies():
    steps = {name: first(r"^(1\. Read `AGENTS\.md` alone.*?)^2\.", skill, name) for name, skill in SKILLS.items()}
    expect(len(set(steps.values())) == 1, f"Step 1 differs between {sorted(steps)}. It protects customer material, so make all copies the same.")
    lines = {name: first(r"^(People only: .*?)$", template, name) for name, template in TEMPLATES.items()}
    expect(len(set(lines.values())) == 1, f"The 'People only' line differs between {sorted(lines)}. Make all copies the same.")


def links():
    def anchors(content):
        return {re.sub(r"[^\w\- ]", "", h.lower()).strip().replace(" ", "-") for h in re.findall(r"^#+ (.+)$", content, re.M)}

    urls = {}
    for path, content in text.items():
        for target, anchor in re.findall(r"\]\((?!https?:)([^)#\s]*)#?([^)\s]*)\)", content):
            file = path.parent / target if target else path
            if not file.exists():
                errors.append(f"{path}: the link to {target} goes nowhere.")
            elif anchor and file.suffix == ".md" and anchor not in anchors(file.read_text()):
                errors.append(f"{path}: {target}#{anchor} has no such heading. Copy the heading's current name.")
        if path.parts[0] != "specs":
            for url in re.findall(r"https?://[^)\s>\"`]+", content):
                urls.setdefault(url, path)
    # history.md quotes this dead link from the original.
    urls.pop("https://microsoft.github.io/code-with-engineering-playbook/SPRINT-STRUCTURE/", None)

    def status(url):
        for _ in range(2):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as page:
                    return page.status
            except urllib.error.HTTPError as error:
                return error.code
            except OSError as error:
                reason = str(error)
        return reason

    with ThreadPoolExecutor(8) as pool:
        for url, code in zip(urls, pool.map(status, urls)):
            # Sites refuse robots with 401, 403 or 429, so only a missing page is an error.
            if code in (404, 410):
                errors.append(f"{urls[url]}: {url} is gone ({code}). Find the new address, or remove the link.")
            elif isinstance(code, str) or code >= 500:
                print(f"Not checked, the site did not answer: {url} ({code})")


for check in (limits, acceptance, approvals, versions, copies, links):
    check()
print("\n".join(errors) or "ok")
raise SystemExit(bool(errors))
