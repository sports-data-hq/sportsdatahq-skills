#!/usr/bin/env python3
"""Checks every skill: frontmatter, name = folder, description length and form, house rules, and that every
tool it names exists on its sport's API (scripts/tools.json, refreshed from the live tool lists)."""
import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOLS = json.loads((ROOT / "scripts/tools.json").read_text())
SPORT_OF = {"hockey-data": "nhl", "american-football-data": "nfl", "basketball-data": "nba", "baseball-data": "mlb", "soccer-data": "soccer", "tennis-data": "tennis", "golf-data": "golf", "mma-data": "mma", "cricket-data": "cricket"}
ALL_TOOLS = set().union(*TOOLS.values())
BANNED = re.compile(r"\b(kelly|bankroll|unit siz|stake siz|bet siz|best bets?|value bets?|lock of the|how much to (bet|wager))\b", re.I)
problems = []
# Every link from a skill to our sites carries utm_source=skills&utm_medium=<plugin>&utm_campaign=<skill> (scripts/add_utm.py adds them).
sys.path.insert(0, str(ROOT / "scripts"))
from add_utm import URL, is_brand, tag
for skill in sorted(ROOT.glob("plugins/*/skills/*/SKILL.md")):
    plugin, name = skill.parts[-4], skill.parent.name
    text = skill.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m: problems.append(f"{skill}: no frontmatter"); continue
    fm = m.group(1)
    fname = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r'^description:\s*"?(.*?)"?\s*$', fm, re.M)
    if not fname or fname.group(1).strip() != name: problems.append(f"{name}: name != folder")
    if not desc: problems.append(f"{name}: no description")
    else:
        d = desc.group(1)
        if len(d) > 1024: problems.append(f"{name}: description {len(d)} chars")
        if not re.match(r"Use (when|this skill when|before)", d): problems.append(f"{name}: description should start 'Use when'")
    for u in URL.findall(text):
        if is_brand(u) and tag(u, plugin, name) != u.rstrip(".,;"): problems.append(f"{name}: untagged link {u} (run scripts/add_utm.py)")
    if "free key (no card)" not in text: problems.append(f"{name}: no free-key line (run scripts/add_utm.py)")
    if "—" in text: problems.append(f"{name}: em dash")
    for b in BANNED.finditer(text): problems.append(f"{name}: banned term '{b.group(0)}'")
    if len(text.splitlines()) > 500: problems.append(f"{name}: over 500 lines")
    sport = SPORT_OF.get(plugin)
    known = set(TOOLS[sport]) if sport else ALL_TOOLS
    # A tool named in a "do not invent X" warning or a "X -> use Y" table is not a call.
    NOT_A_CALL = re.compile(r"invent|not exist|doesn.t exist|no such|instead|yourself|compute|closest|\| *Use `|not a tool|not on (this|every)", re.I)
    for line in text.splitlines():
        if NOT_A_CALL.search(line): continue
        # "| `wished_for_tool` | how to get it from real tools |" rows: the first cell names a tool that does not exist.
        row = re.match(r"^\|\s*`([a-z_]+)`\s*\|(.*)\|", line)
        if row and row.group(1) not in known and (re.search(r"`(?:get|list|search)_[a-z_]+`", row.group(2)) or re.search(r"\b(derive|implement|build|compute|use|not available|not a direct|calculate|ask|split by)\b", row.group(2), re.I)):
            continue
        for t in set(re.findall(r"`((?:get|list|search)_[a-z_]+)", line)):
            if t not in known: problems.append(f"{name}: tool {t} not on {sport or 'any'} API")
import subprocess
if subprocess.run([sys.executable, str(ROOT / "scripts" / "gen_skills_index.py"), "--check"]).returncode:
    problems.append("docs/skills.md is out of date")
print(f"{len(list(ROOT.glob('plugins/*/skills/*/SKILL.md')))} skills checked")
for p in problems: print("PROBLEM", p)
sys.exit(1 if problems else 0)
