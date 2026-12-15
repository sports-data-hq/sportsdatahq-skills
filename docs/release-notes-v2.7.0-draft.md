# v2.7.0 (draft, not published)

**Skills now have an automated eval runner.**

- New `scripts/run_evals.py`. `--check` validates all 87 `evals/evals.json` files without network (task and trigger counts, and every tool an expectation names exists on that sport's API). CI runs it on every push.
- `--live` runs each task prompt with the skill loaded against the sport's live MCP server and grades tool choice: every tool the expectation names must be called, and no tool outside the sport's API may be used. It writes `evals-report.json`. It spends model tokens and tool credits, so it is run by hand, not in CI.
- 137 tasks are graded on tool choice. The other 135 describe judgment (for example declining to build a parlay) and are listed as manual.

Install: `npx skills add sports-data-hq/sportsdatahq-skills`

Full list: [CHANGELOG](../CHANGELOG.md).

Before publishing: bump the version in the plugin manifests and `catalog.json`, add the 2.7.0 entry to `CHANGELOG.md`, move this file to `release-notes-v2.7.0.md`, then tag.
