#!/usr/bin/env python3
"""Regenerates docs/skills.md from catalog.json and scripts/summaries.json.

Run after adding or renaming a skill. `python scripts/gen_skills_index.py --check`
exits 1 if docs/skills.md is out of date (validate.py runs it).
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "skills.md"

SPORTS = [
    ("sports-analytics-core", "Any sport (modeling and data)"),
    ("soccer-data", "Soccer"),
    ("basketball-data", "Basketball"),
    ("american-football-data", "Football"),
    ("baseball-data", "Baseball"),
    ("hockey-data", "Hockey"),
    ("tennis-data", "Tennis"),
    ("golf-data", "Golf"),
    ("mma-data", "UFC and MMA"),
    ("cricket-data", "Cricket"),
]


def first_ask(desc):
    m = re.search(r"'([^']{6,80})'", desc)
    return m.group(1) if m else ""


def build():
    skills = json.loads((ROOT / "catalog.json").read_text())["skills"]
    summ = json.loads((ROOT / "scripts" / "summaries.json").read_text())
    lines = [
        "# All skills",
        "",
        f"{len(skills)} skills across nine sports, generated from `catalog.json`. Each links to its playbook. "
        "Install them all with `npx skills add sports-data-hq/sportsdatahq-skills`, or one with `--skill <name>`.",
        "",
        "[Back to the README](../README.md)",
        "",
    ]
    for plugin, label in SPORTS:
        rows = sorted((s for s in skills if s["plugin"] == plugin), key=lambda s: s["name"])
        if not rows:
            continue
        lines += [f"## {label}", "", f"Plugin `{plugin}`, {len(rows)} skills", "",
                  "| Skill | What it does | Try asking |", "|---|---|---|"]
        for s in rows:
            n = s["name"]
            ask = first_ask(s["description"])
            ask = f'"{ask}"' if ask else ""
            what = summ.get(n, "").replace("|", "/")
            lines.append(f"| [`{n}`](../plugins/{plugin}/skills/{n}/SKILL.md) | {what} | {ask} |")
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    text = build()
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text() != text:
            print("docs/skills.md is out of date: run python scripts/gen_skills_index.py")
            sys.exit(1)
        print("docs/skills.md is current")
    else:
        OUT.write_text(text)
        print("wrote", OUT.relative_to(ROOT))
