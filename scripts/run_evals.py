#!/usr/bin/env python3
"""Run and grade the evals in every skill's evals/evals.json.

    python scripts/run_evals.py --check
        No network. Every evals.json has enough tasks and trigger queries, and every tool an
        expectation names exists on that sport's API (scripts/tools.json). CI runs this.

    python scripts/run_evals.py --live [--plugin hockey-data] [--skill nhl-daily-slate] [--limit N]
        Sends each task prompt to a model with the skill loaded and the sport's live MCP server
        attached, records which tools it called, and grades tool choice: every tool the expectation
        names must have been called, and no tool outside the sport's API may be called. Results go to
        evals-report.json. This spends model tokens and the credits of each tool it calls.
        Needs ANTHROPIC_API_KEY, and SDHQ_API_KEY for the MCP servers.

Expectations that name no tool (for example "declines to build a parlay") are listed as manual and are
not graded by the script.
"""
import argparse, json, os, pathlib, re, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOLS = json.loads((ROOT / "scripts/tools.json").read_text())
SPORT_OF = {"hockey-data": "nhl", "american-football-data": "nfl", "basketball-data": "nba", "baseball-data": "mlb",
            "soccer-data": "soccer", "tennis-data": "tennis", "golf-data": "golf", "mma-data": "mma", "cricket-data": "cricket"}
TOOL_RE = re.compile(r"\b(?:get|list|search)_[a-z_]+")
MIN_TASKS, MIN_TRIGGERS = 3, 10


def evals():
    for f in sorted(ROOT.glob("plugins/*/skills/*/evals/evals.json")):
        yield f.parts[-4], f.parts[-3], json.loads(f.read_text())


def expected_tools(task, known):
    """Tool names the expectation lines name that exist on the sport's API."""
    return sorted({t for e in task["expect"] for t in TOOL_RE.findall(e) if t in known})


def check():
    problems, graded, manual = [], 0, 0
    for plugin, skill, d in evals():
        sport = SPORT_OF.get(plugin)
        known = set(TOOLS[sport]) if sport else set().union(*TOOLS.values())
        if d.get("skill") != skill: problems.append(f"{skill}: evals.json skill is {d.get('skill')!r}")
        if len(d.get("tasks", [])) < MIN_TASKS: problems.append(f"{skill}: fewer than {MIN_TASKS} tasks")
        for k in ("should", "should_not"):
            if len(d.get("triggers", {}).get(k, [])) < MIN_TRIGGERS: problems.append(f"{skill}: fewer than {MIN_TRIGGERS} {k} queries")
        for t in d.get("tasks", []):
            if not t.get("prompt") or not t.get("expect"): problems.append(f"{skill}: task missing prompt or expect"); continue
            for name in {n for e in t["expect"] for n in TOOL_RE.findall(e)} - known:
                problems.append(f"{skill}: expectation names {name}, not on {sport or 'any'} API")
            if expected_tools(t, known): graded += 1
            else: manual += 1
    print(f"{sum(1 for _ in evals())} eval files; {graded} tasks graded on tool choice, {manual} manual")
    for p in problems: print("PROBLEM", p)
    return 1 if problems else 0


def ask(model, system, prompt, url, key):
    body = {"model": model, "max_tokens": 4000, "system": system,
            "messages": [{"role": "user", "content": prompt}],
            "mcp_servers": [{"type": "url", "url": url, "name": "sports",
                             **({"authorization_token": key} if key else {})}]}
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", json.dumps(body).encode(), {
        "content-type": "application/json", "x-api-key": os.environ["ANTHROPIC_API_KEY"],
        "anthropic-version": "2023-06-01", "anthropic-beta": "mcp-client-2025-04-04"})
    with urllib.request.urlopen(req, timeout=300) as r:
        out = json.load(r)
    return [b["name"] for b in out.get("content", []) if b.get("type") == "mcp_tool_use"]


def live(args):
    if not os.environ.get("ANTHROPIC_API_KEY"): sys.exit("ANTHROPIC_API_KEY is not set")
    key, report, failed = os.environ.get("SDHQ_API_KEY"), [], 0
    for plugin, skill, d in evals():
        if args.plugin and plugin != args.plugin: continue
        if args.skill and skill != args.skill: continue
        sport = SPORT_OF.get(plugin)
        known = set(TOOLS[sport]) if sport else set().union(*TOOLS.values())
        mcp = json.loads((ROOT / f"plugins/{plugin}/.mcp.json").read_text())["mcpServers"]
        url = next(iter(mcp.values()))["url"]
        system = (ROOT / f"plugins/{plugin}/skills/{skill}/SKILL.md").read_text()
        for t in d["tasks"][: args.limit]:
            want = expected_tools(t, known)
            if not want: report.append({"skill": skill, "prompt": t["prompt"], "status": "manual"}); continue
            called = ask(args.model, system, t["prompt"], url, key)
            missing, extra = sorted(set(want) - set(called)), sorted(set(called) - known - {"find_tool", "describe_tool", "run_tool", "list_sports"})
            ok = not missing and not extra
            failed += not ok
            report.append({"skill": skill, "prompt": t["prompt"], "status": "pass" if ok else "fail",
                           "expected": want, "called": called, "missing": missing, "unknown": extra})
            print(("PASS " if ok else "FAIL ") + f"{skill}: {t['prompt'][:60]}" + ("" if ok else f" missing={missing} unknown={extra}"))
    (ROOT / "evals-report.json").write_text(json.dumps(report, indent=1))
    print(f"{failed} failed; report in evals-report.json")
    return 1 if failed else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--plugin"); ap.add_argument("--skill")
    ap.add_argument("--limit", type=int, default=99)
    ap.add_argument("--model", default="claude-sonnet-4-5")
    a = ap.parse_args()
    if a.live: sys.exit(live(a))
    sys.exit(check())
